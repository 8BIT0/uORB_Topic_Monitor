#include "mailbox_checker.h"
#include "inttypes.h"

#define _TOPIC_REG_POS(x) (x / 8)
#define _TOPIC_REG_BIT(x) (x % 8)

size_t mailbox_checker::_sec_size = 0;
uint8_t mailbox_checker::_sec_sum = 0;

mailbox_checker::mailbox_checker(uint16_t topic_sum, uint8_t sec_sum, uint8_t *s_sec_addr, size_t sec_size) {
    mailbox_checker::_sec_size = sec_size;
    mailbox_checker::_sec_sum = sec_sum;
    mailbox_checker::_p_sec = s_sec_addr;

    if (topic_sum) {
        uint8_t list_size = (topic_sum / 8) + ((topic_sum % 8) ? 1 : 0);
        _update_reg_list = new uint8_t [list_size];
        
        if (_update_reg_list != nullptr) {
            memset(_update_reg_list, 0, list_size);
            _update_reg_list_size = list_size;
        }
    }
}

mailbox_checker::~mailbox_checker() {
    if (_update_reg_list) {
        delete [] _update_reg_list;
        _update_reg_list = nullptr;
    }

    /* clear map */
    for (auto it = _statistic_map.begin(); it != _statistic_map.end(); ) {
        if (it->second != nullptr) {
            delete it->second;
            it->second = nullptr;
        }

        it = _statistic_map.erase(it);
    }
}

bool mailbox_checker::create_thread() {
    if (_running)
        return true;

    if (pthread_create(&_thread, nullptr, mailbox_checker::entry, this) < 0) {
        printf("[ mailbox checker ] create thread failed\n");
        return false;
    }

    printf("[ mailbox checker ] thread created\n");
    return true;
}

bool mailbox_checker::destroy_thread() {
    if (!_running)
        return true;

    _running = false;

    pthread_join(_thread, nullptr);
    _thread = 0;
    printf("[ mailbox checker ] thread destroyed\n");

    return true;
}

void* mailbox_checker::entry(void *arg) {
    mailbox_checker *checker = reinterpret_cast<mailbox_checker *>(arg);

    if (checker == nullptr)
        return nullptr;

    checker->run();
    return arg;
}

void mailbox_checker::run() {
    _running = true;

    while (true) {
        check_update();

        usleep(100);
    }
}

void mailbox_checker::check_update() {

    if ((_sec_sum == 0) || (_sec_size == 0) || (_p_sec == nullptr))
        return;

    mem_r_block();
    for (uint8_t i = 0; i < _sec_sum; i ++) {
        uint8_t *mb_addr = (_p_sec + (i * _sec_size));
        uint8_t *header_addr = mb_addr + SHARE_MEM_SYNC_SIZE;

        sync_mailbox_t *mb = reinterpret_cast<sync_mailbox_t *>(mb_addr);
        share_data_header_t *header = reinterpret_cast<share_data_header_t *>(header_addr);

        if (mb && (static_cast<MailboxState>(mb->state) == MailboxState::MAILBOX_UPDATED)) {
            mem_w_block();
            mb->state = static_cast<uint8_t>(MailboxState::MAILBOX_ACCESSING);

            /* statistic */
            update_map(header);

            /* process with raw data, send data to cache */
            if (_monitor_ins != nullptr)
                _monitor_ins->write(header_addr, (sizeof(share_data_header_t) + header->size));

            mem_w_block();
            mb->state = static_cast<uint8_t>(MailboxState::MAILBOX_IDLE);
        }
    }
}

void mailbox_checker::update_map(share_data_header_t *header) {
    bool create_new_statistic = false;
    statistic *topic_statistic = nullptr;

    if (header == nullptr)
        return;

    if ((_update_reg_list != nullptr) && (header->id < _update_reg_list_size)) {
        uint8_t pos = _TOPIC_REG_POS(header->id);
        uint8_t bit = _TOPIC_REG_BIT(header->id);

        /* search reg list */
        if ((_update_reg_list[pos] & (1U << bit)) == 0)
            create_new_statistic = true;

        _update_reg_list[pos] |= (1U << bit);
    } else {
        /* search map (developing) */
        auto it = _statistic_map.find(header->id);
        if (it == _statistic_map.end()) {
            create_new_statistic = true;
        } else {
            topic_statistic = it->second;
        }
    }

    if (create_new_statistic) {
        topic_statistic = new statistic(header->ts, std::string(header->o_name), header->id);
        if (topic_statistic == nullptr)
            return;

        /* add new item into _statistic_map */
        _statistic_map[header->id] = topic_statistic;
    } else if (topic_statistic == nullptr) {
        /* get statistic pointer from map */
        auto it = _statistic_map.find(header->id);
        if (it != _statistic_map.end()) {
            topic_statistic = it->second;
        } else
            return;
    }

    if (topic_statistic != nullptr)
        topic_statistic->update(header);
}


