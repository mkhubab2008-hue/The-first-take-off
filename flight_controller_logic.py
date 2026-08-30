def pid_equation(error, p_gain, i_gain, d_gain, prev_error, prev_i_term, dt):
    if dt <= 0:
        raise ValueError("dt must be > 0")

    p_term = p_gain * error
    i_term = prev_i_term + i_gain * (error + prev_error) * dt / 2.0
    d_term = d_gain * (error - prev_error) / dt
    output = p_term + i_term + d_term

    if output > 400:
        output = 400
    elif output < -400:
        output = -400

    return output, error, i_term


def controller_update(
    desired_rate_roll,
    desired_rate_pitch,
    desired_rate_yaw,
    actual_roll,
    actual_pitch,
    actual_yaw,
    throttle,
    state,
    dt,
):
    p_roll = 0.6
    p_pitch = 0.6
    p_yaw = 2.0
    i_roll = 3.5
    i_pitch = 3.5
    i_yaw = 12.0
    d_roll = 0.03
    d_pitch = 0.03
    d_yaw = 0.0

    error_roll = desired_rate_roll - actual_roll
    error_pitch = desired_rate_pitch - actual_pitch
    error_yaw = desired_rate_yaw - actual_yaw

    input_roll, new_error_roll, new_i_roll = pid_equation(
        error_roll,
        p_roll,
        i_roll,
        d_roll,
        state["prev_error_roll"],
        state["prev_i_roll"],
        dt,
    )
    input_pitch, new_error_pitch, new_i_pitch = pid_equation(
        error_pitch,
        p_pitch,
        i_pitch,
        d_pitch,
        state["prev_error_pitch"],
        state["prev_i_pitch"],
        dt,
    )
    input_yaw, new_error_yaw, new_i_yaw = pid_equation(
        error_yaw,
        p_yaw,
        i_yaw,
        d_yaw,
        state["prev_error_yaw"],
        state["prev_i_yaw"],
        dt,
    )

    input_throttle = throttle * 4.0
    motor1 = input_throttle - input_roll - input_pitch - input_yaw
    motor2 = input_throttle - input_roll + input_pitch + input_yaw
    motor3 = input_throttle + input_roll + input_pitch - input_yaw
    motor4 = input_throttle + input_roll - input_pitch + input_yaw

    motor_values = [motor1, motor2, motor3, motor4]
    motor_values = [max(0, min(1023, int(value))) for value in motor_values]

    state["prev_error_roll"] = new_error_roll
    state["prev_i_roll"] = new_i_roll
    state["prev_error_pitch"] = new_error_pitch
    state["prev_i_pitch"] = new_i_pitch
    state["prev_error_yaw"] = new_error_yaw
    state["prev_i_yaw"] = new_i_yaw

    return motor_values, state
