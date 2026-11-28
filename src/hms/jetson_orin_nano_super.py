#!/usr/bin/env python3

import glob


class JetsonOrinNanoSuper:
    def __init__(self):
        self.thermal = self._get_thermal()
        self.gpu_clock_speed = self._get_gpu_clock_speed()
        self.gpu_usage = self._get_gpu_usage()

    def _get_thermal(self):
        """
        get components thermal readings
        unit: C
        """

        # skip cvX as no camera is installed
        thermal_names = ["cpu", "gpu", "soc0", "soc1", "soc2", "tj"]
        thermal = dict.fromkeys(thermal_names, None)
        thermal_file = dict.fromkeys(thermal_names, None)

        for zone in glob.glob("/sys/class/thermal/thermal_zone*"):
            try:
                with open(f"{zone}/type", "rt") as f:
                    name = f.read().strip().removesuffix("-thermal")

                if name in thermal:
                    thermal_file[name] = f"{zone}/temp"
            except:
                continue

        for component in thermal_file:
            if thermal_file[component]:
                try:
                    with open(f"{thermal_file[component]}", "rt") as f:
                        temp = int(f.read().strip()) / 1000

                        thermal[component] = temp
                except:
                    continue

        return thermal

    def _get_gpu_clock_speed(self):
        """
        get GPU running clock speed
        unit: MHz
        """
        clock_speed = {
            "gpu_clock_speed": None,
        }

        try:
            with open("/sys/class/devfreq/17000000.gpu/cur_freq", "rt") as f:
                current_clock_speed = int(f.read().strip()) / 1000000

                clock_speed["gpu_clock_speed"] = current_clock_speed
        except:
            pass

        return clock_speed

    def _get_gpu_usage(self):
        """
        get GPU utilization percentage
        unit: % in 100 unit
        """
        usage = {
            "gpu_usage": None,
        }

        try:
            with open("/sys/devices/platform/17000000.gpu/load", "rt") as f:
                load = int(f.read().strip()) / 10

                usage["gpu_usage"] = load
        except:
            pass

        return usage
