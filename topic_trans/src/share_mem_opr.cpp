#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
#include "sys/ioctl.h"
#include "share_mem_opr.h"

share_mem_opr::share_mem_opr() {
}

share_mem_opr::~share_mem_opr() {
}

bool share_mem_opr::open_dev() {
    sync_mailbox_t *mb_tmp;
    
    if (_init)
        return true;

    /* open share memory device */
    _share_mem_fd = shm_open(SHAER_MEM_DEV, O_RDWR, 0);
    if (_share_mem_fd < 0) {
        printf("[ ERROR share mem ]\t open %s failed\n", SHAER_MEM_DEV);
        return false;
    }

    /* get base info */
    _mem_ptr = (uint8_t *)mmap(nullptr, SHARE_MEM_SYNC_SIZE, PROT_READ | PROT_WRITE, MAP_SHARED, _share_mem_fd, 0);
    if (_mem_ptr == MAP_FAILED) {
        printf("[ ERROR share mem ]\t mmap failed");
        close(_share_mem_fd);
        return false;
    }

    /* check share info */
    mem_r_block();
    
    mb_tmp = reinterpret_cast<sync_mailbox_t *>(_mem_ptr);
    _req_size = mb_tmp->sec_sum * mb_tmp->single_sec_size + mb_tmp->compress_size;
    _sec_num = mb_tmp->sec_sum;
    _single_sec_size = mb_tmp->single_sec_size;
    _compress_size = mb_tmp->compress_size;
    _topic_sum = mb_tmp->topic_sum;

    printf("[ share mem ] share mem ptr: %p\n", mb_tmp);
    printf("[ share mem ] sec num: %d\n", mb_tmp->sec_sum);
    printf("[ share mem ] single sec size: %d\n", mb_tmp->single_sec_size);
    printf("[ share mem ] total require memory space: %d\n", _req_size);
    printf("[ share mem ] heatshrink compress size: %d\n", _compress_size);
    printf("[ share mem ] topic sum: %d\n", _topic_sum);

    /* remap memory */
    munmap(_mem_ptr, SHARE_MEM_SYNC_SIZE);
    _mem_ptr = nullptr;

    _mem_ptr = (uint8_t *)mmap(nullptr, _req_size, PROT_READ | PROT_WRITE, MAP_SHARED, _share_mem_fd, 0);
    if (_mem_ptr == MAP_FAILED) {
        printf("[ ERROR share mem ]\t mmap failed\n");
        close(_share_mem_fd);
        return false;
    }

    _init = true;
    return true;
}

bool share_mem_opr::close_dev() {
    if (_req_size && _mem_ptr)
        munmap(_mem_ptr, _req_size);
    
    if (_share_mem_fd)
        close(_share_mem_fd);

    _mem_ptr = nullptr;
    _sec_num = 0;
    _req_size = 0;
    _single_sec_size = 0;
    _share_mem_fd = -1;
    _init = false;
    return true;
}

uint8_t *share_mem_opr::get_sec_addr(uint8_t index) {
    uint8_t *p_tmp_addr = nullptr;
    
    if ((_sec_num <= 0) || \
        (_mem_ptr == nullptr) || \
        (_req_size == 0) || \
        (_single_sec_size == 0) || \
        (_share_mem_fd < 0) || \
        (index >= _sec_num))
        return nullptr;

    p_tmp_addr = _mem_ptr;
    p_tmp_addr += (index * _single_sec_size);

    return p_tmp_addr;
}

stream_t share_mem_opr::get_compress_stream() {
    stream_t compress_stream;

    memset(&compress_stream, 0, sizeof(stream_t));

    if ((_compress_size != 0) && (_mem_ptr != nullptr)) {
        compress_stream.capacity = _compress_size;
        
        mem_r_block();
        compress_stream.p_buf = _mem_ptr + (_req_size - _compress_size);
    }

    return compress_stream;
}


