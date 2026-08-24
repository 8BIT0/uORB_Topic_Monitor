from udp_socket import udp_socket as UdpSocket
from decoder import Decoder
import queue
import time

decoder = None
heatshrink_data = None
heatshrink_size = 0
heatshrink_valid = False
Socket = UdpSocket()

def update_heatshrink():
    global heatshrink_data
    global heatshrink_size
    global heatshrink_valid
    global decoder

    # request heatshrink data and size
    while not heatshrink_valid:
        heatshrink_size = Socket.send_request_heatshrink_info()

        if heatshrink_size is not None and heatshrink_size != 0:
            heatshrink_data = Socket.send_request_heatshrink_data(heatshrink_size)
            if heatshrink_data is not None:
                heatshrink_valid = True
                decoder = Decoder(heatshrink_data)
                break

        time.sleep(0.5)

def update_topic():
    global decoder
    
    # start receive topic data
    while decoder is not None:
        raw_topic = Socket.receive_topic()
        if (len(raw_topic) > 0):
            msg_lst = decoder.decode_all_headers(raw_topic)

            for topic, data in msg_lst:
                # display rate_ladrc_roll  message data
                if topic == "rate_ladrc_roll":
                    print(f'exp:{data.set_point :> 4.4f} mea:{data.cur_mea :> 4.4f} v1:{data.v1 :> 4.4f} v2:{data.v2 :> 4.4f} z1:{data.z1 :> 4.4f} z2:{data.z2 :> 4.4f}')

                # display rate_ladrc_pitch message data
                # display rate_ladrc_yaw   message data

def main():
    update_heatshrink()
    update_topic()

main()