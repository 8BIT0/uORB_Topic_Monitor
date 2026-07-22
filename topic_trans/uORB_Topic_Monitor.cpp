#include <unistd.h>
#include <stdbool.h>
#include <sys/time.h>
#include "share_mem_opr.h"
#include "mailbox_checker.h"
#include "transmit.h"
#include "cache.h"

/* definition */
#define CACHE_PAGE          2
#define CACHE_SIZE          (2 Kb)

#define PROTO_BUF_SIZE      CACHE_SIZE

#define UDP_SEND_PORT_DEF   1026
#define UDP_RECV_PORT_DEF   1025
#define UDP_DEST_IP         "127.0.0.1" /* local */

#define WAIT_ACK_TIMEOUT    2           /* unit: sec */

/* internal vriable */
share_mem_opr share_mem;
mailbox_checker *mb_chk = nullptr;
cache::monitor *cache_monitor = nullptr;
uint8_t dump_buf[PROTO_BUF_SIZE];
udp_port *udp = nullptr;
transmit *trans = nullptr;

int main(int argc, char *argv[]) {
    uint8_t pthread_num = 0;
    stream_t compress_stream;
    stream_t decode_stream;
    uint16_t topic_sum = 0;
    uint8_t decode_buf[128];

    memset(dump_buf, 0, PROTO_BUF_SIZE);
    
    memset(&compress_stream, 0, sizeof(stream_t));
    memset(&decode_stream, 0, sizeof(stream_t));

    /* init udp port */
    udp = new udp_port(UDP_SEND_PORT_DEF, UDP_RECV_PORT_DEF, std::string(UDP_DEST_IP));
    if (udp == nullptr) {
        printf("[ uORB Topic Monitor ] create port failed\n");
        return -1;
    }

    /* init transmit */
    trans = new transmit(udp);
    if (trans == nullptr) {
        printf("[ uORB Topic Monitor ] create transmit failed\n");
        return -1;
    }

    /* init share memory */
    if (!share_mem.open_dev()) {
        printf("[ uORB Topic Monitor ] share mem open failed\n");
        return -1;
    }

    /* init cache */
    cache_monitor = new cache::monitor(CACHE_PAGE, CACHE_SIZE);
    if (cache_monitor == nullptr) {
        printf("[ uORB Topic Monitor ] cache create failed\n");
        return -1;
    }

    /* init mailbox checker */
    mb_chk = new mailbox_checker(share_mem.get_topic_sum(), \
                                 share_mem.get_sec_num(), \
                                 share_mem.get_mem_ptr(), \
                                 share_mem.get_single_sec_size());
    if (mb_chk == nullptr) {
        printf("[ uORB Topic Monitor ] create mailbox checker failed\n");
        return -1;
    }

    mb_chk->set_cache_ins(cache_monitor);
    mb_chk->create_thread();

    transmit::parse_state req = transmit::parse_state::Parse_None;
    struct timespec now;
    struct timespec req_heatshrinl_ts;
    while (trans != nullptr) {
        clock_gettime(CLOCK_MONOTONIC, &now);
        ssize_t proto_size = 0;

        /* dump uORB topic data from cache */
        if (cache_monitor->can_dump()) {
            proto_size = cache_monitor->dump_to(dump_buf, PROTO_BUF_SIZE);
        }

        /* proto data via socket */
        if (trans->updated()) {
            req = trans->get_req();
            trans->clear_req();
        }

        switch (req) {
            case transmit::parse_state::Request_HeatShrink_Info: {
                transmit::frame_t frame_heatshrink_info;
                uint32_t heatshrink_size = share_mem.get_compress_stream().capacity;
                memset(&frame_heatshrink_info, 0, sizeof(transmit::frame_t));

                printf("[ uORB Topic Monitor ] Request_HeatShrink_Info\n");
                req = transmit::parse_state::Request_HeatShrink_Wait_Ack;
                req_heatshrinl_ts = now;

                frame_heatshrink_info.fill(static_cast<uint8_t>(transmit::parse_state::Ack_HeatShrink_Info), \
                                            reinterpret_cast<uint8_t *>(&heatshrink_size), sizeof(heatshrink_size));
                if (trans) {
                    usleep(1000);
                    trans->send(reinterpret_cast<uint8_t *>(&frame_heatshrink_info), sizeof(transmit::frame_t));
                }
                break;
            }

            /* upload heatshrink and wait ack */
            case transmit::parse_state::Request_Upload_HeatShrink: {
                printf("[ uORB Topic Monitor ] Request_Upload_HeatShrink\n");
                printf("\n");
                req = transmit::parse_state::Request_HeatShrink_Wait_Ack;
                req_heatshrinl_ts = now;

                /* upload heatshrink */
                stream_t heatshrink_steam = share_mem.get_compress_stream();
                if (trans) {
                    usleep(1000);
                    trans->send(heatshrink_steam.p_buf, heatshrink_steam.capacity);
                }
                break;
            }
            
            /* wait receiver send back ack */
            case transmit::parse_state::Request_HeatShrink_Wait_Ack: {
                /* check timeout */
                if ((now.tv_sec - req_heatshrinl_ts.tv_sec) > WAIT_ACK_TIMEOUT) {
                    req = transmit::parse_state::Parse_None;
                    printf("[ uORB Topic Monitor ] Request_HeatShrink_Wait_Ack TimeOut\n");
                }
                break;
            }

            case transmit::parse_state::Request_HeatShrink_Ack: {
                printf("[ uORB Topic Monitor ] Request_HeatShrink_Ack\n");
                memset(&req_heatshrinl_ts, 0, sizeof(struct timespec));
                req = transmit::parse_state::Parse_None;
                break;
            }

            default: {
                if (proto_size)
                    trans->send(dump_buf, proto_size);
                break;
            }
        }

        if (proto_size)
            memset(dump_buf, 0, PROTO_BUF_SIZE);
        
        usleep(100);
    }
    
    mb_chk->destroy_thread();
    
    delete mb_chk;
    delete cache_monitor;
    
    share_mem.close_dev();

    return 0;
}

