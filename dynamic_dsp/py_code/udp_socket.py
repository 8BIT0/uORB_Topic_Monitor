import socket
import struct
import time
from definition.frame import *

class udp_socket():
    def __init__(self, ip = "127.0.0.1", recv_port = 1026, send_port = 1025):
        self.__max_rec_size = (1024 * 1024)
        self.__ip = ip
        self.__recv_port = recv_port
        self.__send_port = send_port

        self.__udp_send = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        
        # bind receive socket port and ip
        self.__udp_recv = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.__udp_recv.bind((self.__ip, self.__recv_port))
        
        self.__MAX_WAIT_MS = 1000

    def send_request_heatshrink_info(self):
        heatshrink_size = 0

        req = frame_t()
        req_buf = req.fill(frame_t.FuncID.Request_HeatShrink_Info, None)
        
        print("send request heatshrink info")
        self.__udp_send.sendto(req_buf, (self.__ip, self.__send_port))
        start_time = time.time()
        while True:
            if ((time.time() - start_time) * 1000) >= self.__MAX_WAIT_MS:
                print(f"request heatshrink info {self.__MAX_WAIT_MS}ms timeout")
                break

            try:
                raw_frame, src_addr = self.__udp_recv.recvfrom(self.__max_rec_size)
            except socket.timeout:
                continue

            if not self.__check_recv_addr__(src_addr) or (len(raw_frame) != ctypes.sizeof(frame_t)):
                print("ACK error")
                continue

            ack = frame_t.from_buffer_copy(raw_frame)
            if (ack.func_id != frame_t.FuncID.Ack_Heatshrink_Info):
                continue

            # set heatshrink_size
            if (len(raw_frame) == ctypes.sizeof(frame_t)):
                param_bytes = bytes(ack.param[0: 4])
                heatshrink_size, = struct.unpack("<I", param_bytes)

                # send ack
                self.__send_heatshrink_ack__()
                break

        print(f"hearshrink size {heatshrink_size}")
        return heatshrink_size

    def send_request_heatshrink_data(self, heatshrink_size):
        heatshrink_data = None

        # after request send. swith to block receive
        req = frame_t()
        req_buf = req.fill(frame_t.FuncID.Request_Upload_HeatShrink, None)
        print("send request heatshrink data")

        self.__udp_send.sendto(req_buf, (self.__ip, self.__send_port))
        start_time = time.time()
        while True:
            heatshrink = None

            if ((time.time() - start_time) * 1000) >= self.__MAX_WAIT_MS:
                print(f"request heatshrink data {self.__MAX_WAIT_MS}ms timeout")
                break
            
            try:
                heatshrink_data, src_addr = self.__udp_recv.recvfrom(self.__max_rec_size)
            except socket.timeout:
                continue

            # check received data addr. compare with destination
            if not self.__check_recv_addr__(src_addr):
                break

            print(f"heatshrink data len {len(heatshrink_data)}")

            if (heatshrink_size == len(heatshrink_data)):
                # send ack
                self.__send_heatshrink_ack__()
                return heatshrink_data

        return None

    def send_to_target(self, data : bytearray, ip : str, port : int):
        self.__udp_send.sendto(data, (ip, port))

    def receive_topic(self):
        data, addr = self.__udp_recv.recvfrom(self.__max_rec_size)
        return data

    def __send_heatshrink_ack__(self):
        req = frame_t()
        req_buf = req.fill(frame_t.FuncID.Request_HeatShrink_Ack, None)
        
        print("send request heatshrink ack")
        self.__udp_send.sendto(req_buf, (self.__ip, self.__send_port))

    def __check_recv_addr__(self, src_addr):
        src_ip, src_port = src_addr
        if src_ip != self.__ip:
            return False

        return True
