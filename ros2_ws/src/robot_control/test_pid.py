from pid import PID


def test_proporsional():
    pid = PID(kp=2.0)
    assert pid.update(setpoint=10, measurement=4, dt=0.1) == 12.0


def test_saturasi_keluaran():
    pid = PID(kp=10.0, out_min=-1.0, out_max=1.0)
    assert pid.update(10, 0, 0.1) == 1.0


def test_anti_windup():
    pid = PID(kp=10.0, ki=5.0, out_min=-1.0, out_max=1.0)
    for _ in range(100):
        pid.update(10, 0, 0.1)
    assert pid.integral == 0.0
