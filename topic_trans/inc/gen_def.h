#pragma once

#ifndef __GEN_DEF_H
#define __GEN_DEF_H

#include <cstdint>
#include <string>

#define Kb * 1024
#define Mb  Kb Kb

#define SHAER_MEM_DEV       "/px4_shm"
#define SHARE_MEM_SYNC_SIZE	256

enum class MailboxState : uint8_t {
    MAILBOX_IDLE,
    MAILBOX_UPDATED,
    MAILBOX_ACCESSING,
};

typedef struct __attribute__((aligned(8))) {
    char o_name[48];
    uint16_t size;
    uint32_t crc32;
    uint64_t ts;
    uint16_t id;
} share_data_header_t;

typedef struct __attribute__((aligned(8))) {
    uint8_t sec_sum;		/* receive application use this data create receive thread */
    uint32_t single_sec_size;
    uint32_t compress_size;
    uint16_t topic_sum;
    uint8_t state;			/* link to MailboxState */
} sync_mailbox_t;

typedef struct {
    uint8_t *p_mailbox;
    uint8_t *p_data_s;
} share_sec_t;

typedef struct {
    uint32_t capacity;
    uint32_t length;
    uint8_t *p_buf;
} stream_t;

typedef struct {
    std::string name;
    std::string type;
    uint8_t array_size;
} field_t;

typedef struct {
    size_t size;
    uint8_t *p_data;
} update_t;

#if defined(__ARM_ARCH) || defined(__aarch64__)
    /* memory write block */
	inline void mem_w_block() { asm volatile ("dmb ishst" ::: "memory"); }
    
    /* memory read block */
	inline void mem_r_block() { asm volatile ("dmb ish" ::: "memory"); }
#elif defined(__x86_64__) || defined(__i386__)
	inline void mem_w_block() { asm volatile ("" ::: "memory"); }
	inline void mem_r_block() { asm volatile ("" ::: "memory"); }
#endif

#endif

