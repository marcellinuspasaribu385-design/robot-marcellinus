class PID:
    def __init__(self, kp, ki=0.0, kd=0.0, out_min=float("-inf"), out_max=float("inf")):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.out_min, self.out_max = out_min, out_max
        self.integral = 0.0
        self.prev_error = 0.0

    def update(self, setpoint, measurement, dt):
        error = setpoint - measurement
        new_integral = self.integral + error * dt
        derivative = (error - self.prev_error) / dt
        self.prev_error = error
        out = self.kp * error + self.ki * new_integral + self.kd * derivative
        # anti-windup: tahan integral saat keluaran jenuh
        if self.out_min <= out <= self.out_max:
            self.integral = new_integral
        return max(self.out_min, min(self.out_max, out))
