#pragma once

#include "esphome/core/component.h"
#include "esphome/components/sensor/sensor.h"
#include "esphome/components/text_sensor/text_sensor.h"
#include "esphome/components/number/number.h"
#include "esphome/components/switch/switch.h"
#include "esphome/components/ezo/ezo.h"
#include <string>
#include <vector>

namespace esphome {
namespace ezo_types {

class EZOSensor : public ezo::EZOSensor {
 public:
  void setup() override;
  void update() override;

  void set_voltage_sensor(sensor::Sensor *voltage_sensor) { voltage_sensor_ = voltage_sensor; }
  void set_reset_reason_sensor(text_sensor::TextSensor *reset_reason_sensor) {
    reset_reason_sensor_ = reset_reason_sensor;
  }
  void set_firmware_version_sensor(text_sensor::TextSensor *firmware_version_sensor) {
    firmware_version_sensor_ = firmware_version_sensor;
  }
  void set_power_control_switch(switch_::Switch *power_switch) { power_control_switch_ = power_switch; }

  // Calibration methods
  void factory_reset();

  // Switch control methods
  void set_temp_compensation_enabled(bool enabled) { temp_compensation_enabled_ = enabled; }
  void set_calibration_mode_enabled(bool enabled) {
    calibration_mode_enabled_ = enabled;
    // Set update interval: 1s for calibration, 5s for normal operation
    this->set_update_interval(enabled ? 1000 : 5000);
  }

 protected:
  void dump_config_base_(const char *sensor_type);
  void handle_common_responses_(const std::string &response);
  void parse_common_status_response_(const std::string &response);
  void parse_common_calibration_response_(const std::string &response);
  void parse_device_information_response_(const std::string &response);

  virtual void handle_custom_response_(const std::string &response) = 0;
  bool is_circuit_powered_() const;
  void reinitialize();

  sensor::Sensor *voltage_sensor_{nullptr};
  text_sensor::TextSensor *reset_reason_sensor_{nullptr};
  text_sensor::TextSensor *firmware_version_sensor_{nullptr};
  switch_::Switch *power_control_switch_{nullptr};

  // Switch control state
  bool temp_compensation_enabled_{false};
  bool calibration_mode_enabled_{false};
};

class PHSensor : public EZOSensor {
 public:
  void setup() override;
  void update() override;
  void dump_config() override;

  void set_temperature_compensation_sensor(sensor::Sensor *temperature_compensation_sensor) {
    temperature_compensation_sensor_ = temperature_compensation_sensor;
  }

  void set_acid_slope_quality_sensor(sensor::Sensor *acid_slope_quality_sensor) {
    acid_slope_quality_sensor_ = acid_slope_quality_sensor;
  }
  void set_alkaline_slope_quality_sensor(sensor::Sensor *alkaline_slope_quality_sensor) {
    alkaline_slope_quality_sensor_ = alkaline_slope_quality_sensor;
  }
  void set_asymmetry_potential_sensor(sensor::Sensor *asymmetry_potential_sensor) {
    asymmetry_potential_sensor_ = asymmetry_potential_sensor;
  }

 protected:
  void handle_custom_response_(const std::string &response) override;
  void parse_temperature_compensation_response_(const std::string &response);
  void parse_slope_response_(const std::string &response);

  sensor::Sensor *temperature_compensation_sensor_{nullptr};
  sensor::Sensor *acid_slope_quality_sensor_{nullptr};
  sensor::Sensor *alkaline_slope_quality_sensor_{nullptr};
  sensor::Sensor *asymmetry_potential_sensor_{nullptr};
};

class ECSensor : public EZOSensor {
 public:
  void setup() override;
  void update() override;
  void dump_config() override;

  void set_tds_sensor(sensor::Sensor *tds_sensor) { tds_sensor_ = tds_sensor; }
  void set_salinity_sensor(sensor::Sensor *salinity_sensor) { salinity_sensor_ = salinity_sensor; }
  void set_relative_density_sensor(sensor::Sensor *relative_density_sensor) {
    relative_density_sensor_ = relative_density_sensor;
  }

  void set_output_ec_enabled(bool enabled) { output_ec_enabled_ = enabled; }
  void set_output_tds_enabled(bool enabled) { output_tds_enabled_ = enabled; }
  void set_output_salinity_enabled(bool enabled) { output_salinity_enabled_ = enabled; }
  void set_output_relative_density_enabled(bool enabled) { output_rd_enabled_ = enabled; }

  void add_cell_constant_callback(std::function<void(float)> &&callback) {
    cell_constant_callback_.add(std::move(callback));
  }
  void add_output_params_callback(std::function<void(bool, bool, bool, bool)> &&callback) {
    output_params_callback_.add(std::move(callback));
  }

  // EC-specific calibration methods
  void set_calibration_point_dry();

  void set_temperature_compensation_sensor(sensor::Sensor *temperature_compensation_sensor) {
    temperature_compensation_sensor_ = temperature_compensation_sensor;
  }

  void set_tds_conversion_factor_number(number::Number *tds_conversion_factor_number) {
    tds_conversion_factor_number_ = tds_conversion_factor_number;
  }

 protected:
  void handle_custom_response_(const std::string &response) override;
  void parse_cell_constant_response_(const std::string &response);
  void parse_output_params_response_(const std::string &response);
  void parse_multi_value_response_(const std::string &response);
  void parse_temperature_compensation_response_(const std::string &response);
  void parse_tds_conversion_factor_response_(const std::string &response);

  sensor::Sensor *tds_sensor_{nullptr};
  sensor::Sensor *salinity_sensor_{nullptr};
  sensor::Sensor *relative_density_sensor_{nullptr};
  sensor::Sensor *temperature_compensation_sensor_{nullptr};
  number::Number *tds_conversion_factor_number_{nullptr};

  bool output_ec_enabled_{true};
  bool output_tds_enabled_{false};
  bool output_salinity_enabled_{false};
  bool output_rd_enabled_{false};

  CallbackManager<void(float)> cell_constant_callback_{};
  CallbackManager<void(bool, bool, bool, bool)> output_params_callback_{};
};

class RTDSensor : public EZOSensor {
 public:
  void setup() override;
  void dump_config() override;

  void add_temp_scale_callback(std::function<void(std::string)> &&callback) {
    temp_scale_callback_.add(std::move(callback));
  }
  void add_datalogger_callback(std::function<void(bool, int)> &&callback) {
    datalogger_callback_.add(std::move(callback));
  }
  void add_temperature_change_callback(std::function<void(float)> &&callback) {
    temperature_change_callback_.add(std::move(callback));
  }

 protected:
  void handle_custom_response_(const std::string &response) override;
  void parse_temp_scale_response_(const std::string &response);
  void parse_datalogger_response_(const std::string &response);
  void check_temperature_change_(float new_temp);

  CallbackManager<void(std::string)> temp_scale_callback_{};
  CallbackManager<void(bool, int)> datalogger_callback_{};
  CallbackManager<void(float)> temperature_change_callback_{};

  float last_temp_compensation_value_{NAN};
  static constexpr float TEMP_CHANGE_THRESHOLD = 0.01f;
};

class ORPSensor : public EZOSensor {
 public:
  void dump_config() override;

  void add_extended_scale_callback(std::function<void(bool)> &&callback) {
    extended_scale_callback_.add(std::move(callback));
  }

 protected:
  void handle_custom_response_(const std::string &response) override;
  void parse_extended_scale_response_(const std::string &response);

  CallbackManager<void(bool)> extended_scale_callback_{};
};

class TDSConversionFactorNumber : public number::Number, public Component {
 public:
  void set_ec_sensor(ECSensor *ec_sensor);

 protected:
  void control(float value) override;

  ECSensor *ec_sensor_{nullptr};
};

}  // namespace ezo_types
}  // namespace esphome
