import unittest

from flight_controller_logic import controller_update, pid_equation


class ControllerLogicTests(unittest.TestCase):
    def test_pid_uses_positive_dt(self):
        with self.assertRaises(ValueError):
            pid_equation(1.0, 0.6, 3.5, 0.03, 0.0, 0.0, 0.0)

    def test_zero_desired_rates_keep_motors_bounded(self):
        state = {
            "prev_error_roll": 0.0,
            "prev_i_roll": 0.0,
            "prev_error_pitch": 0.0,
            "prev_i_pitch": 0.0,
            "prev_error_yaw": 0.0,
            "prev_i_yaw": 0.0,
        }
        motors, state = controller_update(
            desired_rate_roll=0.0,
            desired_rate_pitch=0.0,
            desired_rate_yaw=0.0,
            actual_roll=0.0,
            actual_pitch=0.0,
            actual_yaw=0.0,
            throttle=0,
            state=state,
            dt=0.004,
        )
        self.assertEqual(motors, [0, 0, 0, 0])

    def test_roll_step_response_remains_bounded(self):
        state = {
            "prev_error_roll": 0.0,
            "prev_i_roll": 0.0,
            "prev_error_pitch": 0.0,
            "prev_i_pitch": 0.0,
            "prev_error_yaw": 0.0,
            "prev_i_yaw": 0.0,
        }
        motors, state = controller_update(
            desired_rate_roll=10.0,
            desired_rate_pitch=0.0,
            desired_rate_yaw=0.0,
            actual_roll=0.0,
            actual_pitch=0.0,
            actual_yaw=0.0,
            throttle=80,
            state=state,
            dt=0.004,
        )
        for motor in motors:
            self.assertGreaterEqual(motor, 0)
            self.assertLessEqual(motor, 1023)

    def test_controller_maintains_sane_state_after_multiple_cycles(self):
        state = {
            "prev_error_roll": 0.0,
            "prev_i_roll": 0.0,
            "prev_error_pitch": 0.0,
            "prev_i_pitch": 0.0,
            "prev_error_yaw": 0.0,
            "prev_i_yaw": 0.0,
        }
        for _ in range(200):
            motors, state = controller_update(
                desired_rate_roll=2.5,
                desired_rate_pitch=-1.5,
                desired_rate_yaw=0.5,
                actual_roll=0.0,
                actual_pitch=0.0,
                actual_yaw=0.0,
                throttle=60,
                state=state,
                dt=0.004,
            )
            for motor in motors:
                self.assertGreaterEqual(motor, 0)
                self.assertLessEqual(motor, 1023)


if __name__ == "__main__":
    unittest.main()
