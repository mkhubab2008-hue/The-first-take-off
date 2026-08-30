## 🎥 Demo
Watch The first take off :
## Overview
I wanted to make small esp32c3 based qaudcopter that I could control from my Phone. I first tried to use WiFi, but the WiFi chip on my ESP wouldnt seem to work. So, I switched to BLE. The drone uses an MPU6050 as its Gyroscope.

## Features
-ESP32-C3-SUPERMINI based compact flight controller
-Bluetooth low energy (BLE) phone controller
-250HZ stabilization loop
-PID based stabilization 
-Wireless PID tuning available 

## How it works
The Gyroscope measures the angular velocity and the desired rates of roll pitch and yaw are sent over BLE from an android app that I made using MIT app maker. The micro-controller measures the difference between the desired rates and the current rates then uses a PID loop to calculate the motor input required at each motor to correct the rotation rates in each axis. The loop has a frequency of 250hz so fresh commands are sent to the motor every 4 milliseconds.
## Bill of Materials

| Component                 | Description                                            | Qty | Price (USD) |                                           Link                                          |
| :------------------------ | :----------------------------------------------------- | :-: | ----------: | :-------------------------------------------------------------------------------------: |
| **Microcontroller**       | ESP32-C3 Super Mini Development Board                  |  1  |       $2.21 |      [AliExpress](https://www.aliexpress.com/w/wholesale-esp32-c3-super-mini.html)      |
| **IMU Sensor**            | GY-521 MPU-6050 6-DOF Accelerometer/Gyroscope          |  1  |       $1.59 |         [AliExpress](https://www.aliexpress.com/w/wholesale-gy-521-mpu6050.html)        |
| **Motors & Propellers**   | 8520 Coreless Brushed DC Motors with CW/CCW Propellers |  4  |       $5.81 | [AliExpress](https://www.aliexpress.com/w/wholesale-coreless-motor-8520-propeller.html) |
| **Motor Drivers**         | SI2300 N-Channel MOSFETs (SOT-23)                      |  50 |       $0.99 |             [AliExpress](https://www.aliexpress.com/w/wholesale-si2300.html)            |
| **Flyback Diodes**        | 1N4148 Switching Diodes                                |  50 |       $0.61 |     [AliExpress](https://www.aliexpress.com/w/wholesale-switching-diode-1n4148.html)    |
| **Gate Resistors**        | 200 Ω Resistors                                        | 100 |       $0.99 |    [AliExpress](https://www.aliexpress.com/w/wholesale-200-ohm-1-watt-resistor.html)    |
| **Pull-down Resistors**   | 10 kΩ Resistors                                        | 100 |       $0.99 |      [AliExpress](https://www.aliexpress.com/w/wholesale-10k-pull-up-resistor.html)     |
| **Bulk Capacitors**       | 470 µF Electrolytic Capacitors, 16 V/25 V              |  2  |       $0.76 |        [AliExpress](https://www.aliexpress.com/w/wholesale-470uf-capacitor.html)        |
| **Decoupling Capacitors** | 10 µF Ceramic Capacitors, 25 V X7R                     |  4  |       $1.62 |     [AliExpress](https://www.aliexpress.com/w/wholesale-10uf-ceramic-capacitor.html)    |
| **Power Switch**          | Mini SPST ON/OFF Switch                                |  1  |       $0.42 |        [AliExpress](https://www.aliexpress.com/w/wholesale-mini-spst-switch.html)       |
| **Prototyping Board**     | Double-sided Perfboard, 2 × 8 cm                       |  10 |       $1.20 |     [AliExpress](https://www.aliexpress.com/w/wholesale-double-sided-perfboard.html)    |
| **Wiring**                | 30 AWG Flexible Silicone Wire Kit                      |  1  |       $3.50 |    [AliExpress](https://www.aliexpress.com/w/wholesale-30awg-silicone-wire-kit.html)    |
| **Battery**               | 1S 3.7 V 500 mAh LiPo Battery                          |  1  |       $7.00 |           [AliExpress](https://www.aliexpress.com/item/1005003268560510.html)           |
| **Airframe**              | 3D Printed Frame Service (SLA/Resin)                   |  1  |       $1.00 |                         [JLCPCB](https://jlcpcb.com/3d-printing)                        |
| **Total**                 |                                                        |     |  **$28.69** |                                                                                         |


## Wiring diagram
<img width="1280" height="720" alt="WhatsApp Image 2026-08-29 at 9 00 04 PM" src="https://github.com/user-attachments/assets/24c3bd58-6645-479a-8ef2-4c4cbb09e10e" />



## Programming
*Software required*:-
1) Arduino IDE
2) ESP32C3 libaries
3) MPU6050 library
4) BLE libraries

   
Use [Arduino IDE](https://support.arduino.cc/hc/en-us/articles/360019833020-Download-and-install-Arduino-IDE) to upload the code. You dont need to worry about the libraries theyre jsut used in code and are there for techincal people. The sensor calibration supresses the zero error present in the mpu6050. The script is also inside of the final drone software file. It is of paramount importance that the drone be flat the first two seconds its turned on becuase then the gyro measures angular velocity for those two seconds and then subtracts that from all future readings so the zero error is minimized. In the code I used a low pass filter of 5hz but every motor and every frame is slightly different you may have to use a differenet one you can find the address for the low pass filter in the [Gyro Documentation](https://support.arduino.cc/hc/en-us/articles/360019833020-Download-and-install-Arduino-IDE). Furthermore, I added a BLE characteristic to tune the PID values over bluetooth. But, you'll have to use the nrf connect app for android. Find the drone and match the characteristic uuid with the PID uuid from the code and click up arrow to send bytes and then youd have to send the values in the following format 
"single characteristic for axis, R, P and Y" "number for P" "number for I" "number for D" and send that in one go"
*Customizing the P, I and D gains*:-

In my opinion the only method for obtaining the right gains is just trial error; because everydrone, even if it foollows the same blueprint, will have a different COM and mass. The following guide can be quite helpful in determining the gains:-
<img width="1600" height="412" alt="WhatsApp Image 2026-08-20 at 11 23 37 AM" src="https://github.com/user-attachments/assets/db75dc49-ebe8-4e69-a13f-405428662d1a" />
Furthermore, I think it is also prudent to add the ability to change the PID gains wirelessly as plugging the drone in repeatedly can be quite annoying. I did this by adding a BLE characteristic to wirelessly send the commands from my phone using nrf connect.

## Local software tests (no hardware upload required)

This project now includes a small host-side controller test suite that checks the flight-control logic without uploading to the ESP32 or running the drone on hardware.

### Files
- `tests/test_controller_logic.py` contains the test cases
- `flight_controller_logic.py` contains the pure controller math used by the tests

### Run the tests
From the project root:

```bash
cd /workspaces/The-first-take-off
python3 -m unittest discover -s tests -v
```

### Expected output
A successful run should look like this:

```text
test_controller_maintains_sane_state_after_multiple_cycles ... ok
test_pid_uses_positive_dt ... ok
test_roll_step_response_remains_bounded ... ok
test_zero_desired_rates_keep_motors_bounded ... ok

--------------------------------------------------------------------
Ran 4 tests in 0.001s

OK
```

These tests check the main things that can cause a flip during takeoff:
- the PID code rejects invalid or zero timing values
- a zero desired-rate state stays bounded and does not command unexpected motor power
- a roll step response remains within valid motor limits
- repeated cycles do not drift into invalid motor output values

### Why this matters

The project was previously using a stale PID time step because `prevTime` was never updated in the control loop. That bug can make the controller act like it is operating with the wrong `dt`, which is exactly the sort of issue that makes a drone flip immediately.

The host-side tests are meant to catch this logic issue before any hardware upload is attempted.

## Future Improvements

- Replace the perfboard prototype with a custom PCB.
- Improve vibration isolation for the MPU6050.
- Implement altitude stabilization.
- Add accelerometer-based attitude estimation.
- Improve BLE control latency and reliability.
- Add battery voltage monitoring.
- Reduce overall airframe weight.
- Implement automatic PID tuning.


## References
[Joop brooking](https://youtu.be/2pHdO8m6T7c?si=P6n4U9f9tGHuReG9)
[Carbon aeronautics](https://youtu.be/fQhsgUEnV2w?si=y7ZMMh9MQxei-gJ_)
