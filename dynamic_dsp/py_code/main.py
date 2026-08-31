from udp_socket import udp_socket as UdpSocket
from decoder import Decoder
import matplotlib.pyplot as plt
import threading
import queue
import time

ladrc_q = None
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
    global ladrc_q

    # start receive topic data
    while decoder is not None:
        raw_topic = Socket.receive_topic()
        if (len(raw_topic) > 0):
            msg_lst = decoder.decode_all_headers(raw_topic)

            for topic, data in msg_lst:
                ladrc_d = []

                # display rate_ladrc_roll  message data
                if topic == "rate_ladrc_roll":
                    # print(f'exp:{data.set_point :> 4.4f} mea:{data.cur_mea :> 4.4f} v1:{data.v1 :> 4.4f} v2:{data.v2 :> 4.4f} z1:{data.z1 :> 4.4f} z2:{data.z2 :> 4.4f}')
                    ladrc_d.append(["roll", data.timestamp, data.set_point, data.cur_mea, data.v1, data.v2, data.z1, data.z2])

                if topic == "rate_ladrc_pitch":
                    ladrc_d.append(["pitch", data.timestamp, data.set_point, data.cur_mea, data.v1, data.v2, data.z1, data.z2])

                if topic == "rate_ladrc_yaw":
                    ladrc_d.append(["yaw", data.timestamp, data.set_point, data.cur_mea, data.v1, data.v2, data.z1, data.z2])

                # display rate_ladrc_pitch message data
                # display rate_ladrc_yaw   message data
                if ladrc_q is not None:
                    ladrc_q.put(ladrc_d)

def uORB_monitor_main():
    update_heatshrink()
    update_topic()

def plot():
    fig, ax = plt.subplots()
    td, = ax.plot([], [], label="td")
    v1, = ax.plot([], [], label="v1")
    v2, = ax.plot([], [], label="v2")
    eso, = ax.plot([], [], label="eso")
    z1, = ax.plot([], [], label="z1")
    z2, = ax.plot([], [], label="z2")
    ax.legend()

    # noticed optimize
    # dynamic change y-axis range
    ax.set_ylim(-12,12)

    yaw_timestamp = []

    yaw_td_exp = []
    yaw_td_v1 = []
    yaw_td_v2 = []

    yaw_eso_cur = []
    yaw_eso_z1 = []
    yaw_eso_z2 = []

    def update_canvas():
        max_list_size = 500

        while not ladrc_q.empty():
            ladrc_data_list = ladrc_q.get()

            for ladrc in ladrc_data_list:
                if ladrc[0] == "yaw":
                    yaw_timestamp.append(ladrc[1])

                    yaw_td_exp.append(ladrc[2])
                    yaw_td_v1.append(ladrc[4])
                    yaw_td_v2.append(ladrc[5])

                    yaw_eso_cur.append(ladrc[3])
                    yaw_eso_z1.append(ladrc[6])
                    yaw_eso_z2.append(ladrc[7])

                if len(yaw_timestamp) > max_list_size:
                    yaw_timestamp.pop(0)

                if len(yaw_td_exp) > max_list_size:
                    yaw_td_exp.pop(0)

                if len(yaw_td_v1) > max_list_size:
                    yaw_td_v1.pop(0)

                if len(yaw_td_v2) > max_list_size:
                    yaw_td_v2.pop(0)

                if len(yaw_eso_cur) > max_list_size:
                    yaw_eso_cur.pop(0)

                if len(yaw_eso_z1) > max_list_size:
                    yaw_eso_z1.pop(0)

                if len(yaw_eso_z2) > max_list_size:
                    yaw_eso_z2.pop(0)

        td.set_data(yaw_timestamp, yaw_td_exp)
        v1.set_data(yaw_timestamp, yaw_td_v1)
        v2.set_data(yaw_timestamp, yaw_td_v2)
        eso.set_data(yaw_timestamp, yaw_eso_cur)
        z1.set_data(yaw_timestamp, yaw_eso_z1)
        z2.set_data(yaw_timestamp, yaw_eso_z2)

        ax.relim()
        ax.autoscale_view()
        fig.canvas.draw_idle()

    timer = fig.canvas.new_timer(interval=20) # ms
    timer.add_callback(update_canvas)
    timer.start()
    plt.show()

def main():
    global ladrc_q
    ladrc_q = queue.Queue()

    uORB_thread = threading.Thread(target=uORB_monitor_main, args=())

    uORB_thread.start()

    plot()

    uORB_thread.join()

main()