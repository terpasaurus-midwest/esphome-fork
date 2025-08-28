from esphome import automation
import esphome.codegen as cg
from esphome.components import i2c, number, sensor, switch, text_sensor
from esphome.components.ezo import CONF_ON_SLOPE, EZOSensor, SlopeTrigger
import esphome.config_validation as cv
from esphome.const import (
    CONF_ID,
    CONF_TRIGGER_ID,
    CONF_VOLTAGE,
    DEVICE_CLASS_CONDUCTIVITY,
    DEVICE_CLASS_PH,
    DEVICE_CLASS_TEMPERATURE,
    DEVICE_CLASS_VOLTAGE,
    ENTITY_CATEGORY_CONFIG,
    ENTITY_CATEGORY_DIAGNOSTIC,
    STATE_CLASS_MEASUREMENT,
    UNIT_CELSIUS,
    UNIT_MILLIVOLT,
    UNIT_PH,
    UNIT_VOLT,
)

CODEOWNERS = ["@dephekt"]
DEPENDENCIES = ["i2c", "ezo"]

CONF_TYPE = "type"
CONF_POWER_CONTROL_SWITCH = "power_control_switch"
CONF_RESET_REASON = "reset_reason"
CONF_FIRMWARE_VERSION = "firmware_version"
CONF_TEMPERATURE_COMPENSATION = "temperature_compensation"
CONF_TDS = "tds"
CONF_TDS_CONVERSION_FACTOR = "tds_conversion_factor"
CONF_SALINITY = "salinity"
CONF_RELATIVE_DENSITY = "relative_density"
CONF_ACID_SLOPE_QUALITY = "acid_slope_quality"
CONF_ALKALINE_SLOPE_QUALITY = "alkaline_slope_quality"
CONF_ASYMMETRY_POTENTIAL = "asymmetry_potential"


ezo_types_ns = cg.esphome_ns.namespace("ezo_types")

PHSensor = ezo_types_ns.class_("PHSensor", EZOSensor)
ECSensor = ezo_types_ns.class_("ECSensor", EZOSensor)
RTDSensor = ezo_types_ns.class_("RTDSensor", EZOSensor)
ORPSensor = ezo_types_ns.class_("ORPSensor", EZOSensor)
TDSConversionFactorNumber = ezo_types_ns.class_(
    "TDSConversionFactorNumber", number.Number, cg.Component
)


def _voltage_sensor_schema():
    return sensor.sensor_schema(
        device_class=DEVICE_CLASS_VOLTAGE,
        state_class=STATE_CLASS_MEASUREMENT,
        unit_of_measurement=UNIT_VOLT,
        accuracy_decimals=3,
        icon="mdi:flash",
    )


def _reset_reason_schema():
    return text_sensor.text_sensor_schema(
        icon="mdi:information-outline",
    )


def _firmware_version_schema():
    return text_sensor.text_sensor_schema(
        icon="mdi:chip",
    )


def _temperature_compensation_sensor_schema():
    return sensor.sensor_schema(
        device_class=DEVICE_CLASS_TEMPERATURE,
        state_class=STATE_CLASS_MEASUREMENT,
        unit_of_measurement=UNIT_CELSIUS,
        accuracy_decimals=2,
        icon="mdi:tune",
    )


def _tds_conversion_factor_number_schema():
    return number.number_schema(
        TDSConversionFactorNumber,
        icon="mdi:water-percent",
        entity_category=ENTITY_CATEGORY_CONFIG,
    )


def _acid_slope_quality_sensor_schema():
    return sensor.sensor_schema(
        unit_of_measurement="%",
        accuracy_decimals=1,
        state_class=STATE_CLASS_MEASUREMENT,
        icon="mdi:beaker-minus",
        entity_category=ENTITY_CATEGORY_DIAGNOSTIC,
    )


def _alkaline_slope_quality_sensor_schema():
    return sensor.sensor_schema(
        unit_of_measurement="%",
        accuracy_decimals=1,
        state_class=STATE_CLASS_MEASUREMENT,
        icon="mdi:beaker-plus",
        entity_category=ENTITY_CATEGORY_DIAGNOSTIC,
    )


def _asymmetry_potential_sensor_schema():
    return sensor.sensor_schema(
        unit_of_measurement="mV",
        accuracy_decimals=2,
        state_class=STATE_CLASS_MEASUREMENT,
        icon="mdi:sine-wave",
        entity_category=ENTITY_CATEGORY_DIAGNOSTIC,
    )


CONFIG_SCHEMA = cv.typed_schema(
    {
        "ph": sensor.sensor_schema(
            PHSensor,
            unit_of_measurement=UNIT_PH,
            device_class=DEVICE_CLASS_PH,
            state_class=STATE_CLASS_MEASUREMENT,
            icon="mdi:ph",
        )
        .extend(
            {
                cv.Optional(CONF_POWER_CONTROL_SWITCH): cv.use_id(switch.Switch),
                cv.Optional(CONF_VOLTAGE): _voltage_sensor_schema(),
                cv.Optional(CONF_RESET_REASON): _reset_reason_schema(),
                cv.Optional(CONF_FIRMWARE_VERSION): _firmware_version_schema(),
                cv.Optional(
                    CONF_TEMPERATURE_COMPENSATION
                ): _temperature_compensation_sensor_schema(),
                cv.Optional(CONF_ON_SLOPE): automation.validate_automation(
                    {
                        cv.GenerateID(CONF_TRIGGER_ID): cv.declare_id(SlopeTrigger),
                    }
                ),
                cv.Optional(
                    CONF_ACID_SLOPE_QUALITY
                ): _acid_slope_quality_sensor_schema(),
                cv.Optional(
                    CONF_ALKALINE_SLOPE_QUALITY
                ): _alkaline_slope_quality_sensor_schema(),
                cv.Optional(
                    CONF_ASYMMETRY_POTENTIAL
                ): _asymmetry_potential_sensor_schema(),
            }
        )
        .extend(cv.polling_component_schema("60s"))
        .extend(i2c.i2c_device_schema(None)),
        "ec": sensor.sensor_schema(
            ECSensor,
            unit_of_measurement="µS/cm",
            device_class=DEVICE_CLASS_CONDUCTIVITY,
            state_class=STATE_CLASS_MEASUREMENT,
            icon="mdi:water-check",
        )
        .extend(
            {
                cv.Optional(CONF_POWER_CONTROL_SWITCH): cv.use_id(switch.Switch),
                cv.Optional(CONF_VOLTAGE): _voltage_sensor_schema(),
                cv.Optional(CONF_RESET_REASON): _reset_reason_schema(),
                cv.Optional(CONF_FIRMWARE_VERSION): _firmware_version_schema(),
                cv.Optional(
                    CONF_TEMPERATURE_COMPENSATION
                ): _temperature_compensation_sensor_schema(),
                cv.Optional(CONF_TDS): sensor.sensor_schema(
                    unit_of_measurement="ppm",
                    accuracy_decimals=0,
                    state_class=STATE_CLASS_MEASUREMENT,
                    icon="mdi:water",
                ),
                cv.Optional(CONF_SALINITY): sensor.sensor_schema(
                    unit_of_measurement="ppt",
                    accuracy_decimals=2,
                    state_class=STATE_CLASS_MEASUREMENT,
                    icon="mdi:shaker",
                ),
                cv.Optional(CONF_RELATIVE_DENSITY): sensor.sensor_schema(
                    accuracy_decimals=3,
                    state_class=STATE_CLASS_MEASUREMENT,
                    icon="mdi:scale",
                ),
                cv.Optional(
                    CONF_TDS_CONVERSION_FACTOR
                ): _tds_conversion_factor_number_schema(),
            }
        )
        .extend(cv.polling_component_schema("60s"))
        .extend(i2c.i2c_device_schema(None)),
        "rtd": sensor.sensor_schema(
            RTDSensor,
            unit_of_measurement=UNIT_CELSIUS,
            accuracy_decimals=3,
            device_class=DEVICE_CLASS_TEMPERATURE,
            state_class=STATE_CLASS_MEASUREMENT,
            icon="mdi:thermometer",
        )
        .extend(
            {
                cv.Optional(CONF_POWER_CONTROL_SWITCH): cv.use_id(switch.Switch),
                cv.Optional(CONF_VOLTAGE): _voltage_sensor_schema(),
                cv.Optional(CONF_RESET_REASON): _reset_reason_schema(),
                cv.Optional(CONF_FIRMWARE_VERSION): _firmware_version_schema(),
            }
        )
        .extend(cv.polling_component_schema("60s"))
        .extend(i2c.i2c_device_schema(None)),
        "orp": sensor.sensor_schema(
            ORPSensor,
            unit_of_measurement=UNIT_MILLIVOLT,
            accuracy_decimals=0,
            device_class=DEVICE_CLASS_VOLTAGE,
            state_class=STATE_CLASS_MEASUREMENT,
            icon="mdi:lightning-bolt",
        )
        .extend(
            {
                cv.Optional(CONF_POWER_CONTROL_SWITCH): cv.use_id(switch.Switch),
                cv.Optional(CONF_VOLTAGE): _voltage_sensor_schema(),
                cv.Optional(CONF_RESET_REASON): _reset_reason_schema(),
                cv.Optional(CONF_FIRMWARE_VERSION): _firmware_version_schema(),
            }
        )
        .extend(cv.polling_component_schema("60s"))
        .extend(i2c.i2c_device_schema(None)),
    },
    key=CONF_TYPE,
)


async def setup_atlas_sensor_base(var, config):
    """Common setup for all Atlas EZO sensors"""
    await cg.register_component(var, config)
    await sensor.register_sensor(var, config)
    await i2c.register_i2c_device(var, config)

    if voltage_config := config.get(CONF_VOLTAGE):
        voltage_sensor = await sensor.new_sensor(voltage_config)
        cg.add(var.set_voltage_sensor(voltage_sensor))

    if reset_reason_config := config.get(CONF_RESET_REASON):
        reset_reason_sensor = await text_sensor.new_text_sensor(reset_reason_config)
        cg.add(var.set_reset_reason_sensor(reset_reason_sensor))

    if firmware_version_config := config.get(CONF_FIRMWARE_VERSION):
        firmware_version_sensor = await text_sensor.new_text_sensor(
            firmware_version_config
        )
        cg.add(var.set_firmware_version_sensor(firmware_version_sensor))

    if temperature_compensation_config := config.get(CONF_TEMPERATURE_COMPENSATION):
        temperature_compensation_sensor = await sensor.new_sensor(
            temperature_compensation_config
        )
        cg.add(var.set_temperature_compensation_sensor(temperature_compensation_sensor))

    if power_control_switch_config := config.get(CONF_POWER_CONTROL_SWITCH):
        power_switch = await cg.get_variable(power_control_switch_config)
        cg.add(var.set_power_control_switch(power_switch))


async def to_code(config):
    sensor_type = config[CONF_TYPE]
    var = cg.new_Pvariable(config[CONF_ID])
    await setup_atlas_sensor_base(var, config)

    if sensor_type == "ph":
        for conf in config.get(CONF_ON_SLOPE, []):
            trigger = cg.new_Pvariable(conf[CONF_TRIGGER_ID], var)
            await automation.build_automation(trigger, [(cg.std_string, "x")], conf)

        if acid_slope_config := config.get(CONF_ACID_SLOPE_QUALITY):
            acid_slope_sensor = await sensor.new_sensor(acid_slope_config)
            cg.add(var.set_acid_slope_quality_sensor(acid_slope_sensor))

        if alkaline_slope_config := config.get(CONF_ALKALINE_SLOPE_QUALITY):
            alkaline_slope_sensor = await sensor.new_sensor(alkaline_slope_config)
            cg.add(var.set_alkaline_slope_quality_sensor(alkaline_slope_sensor))

        if asymmetry_potential_config := config.get(CONF_ASYMMETRY_POTENTIAL):
            asymmetry_potential_sensor = await sensor.new_sensor(
                asymmetry_potential_config
            )
            cg.add(var.set_asymmetry_potential_sensor(asymmetry_potential_sensor))

    elif sensor_type == "ec":
        if tds_config := config.get(CONF_TDS):
            tds_sensor = await sensor.new_sensor(tds_config)
            cg.add(var.set_tds_sensor(tds_sensor))

        if salinity_config := config.get(CONF_SALINITY):
            salinity_sensor = await sensor.new_sensor(salinity_config)
            cg.add(var.set_salinity_sensor(salinity_sensor))

        if relative_density_config := config.get(CONF_RELATIVE_DENSITY):
            relative_density_sensor = await sensor.new_sensor(relative_density_config)
            cg.add(var.set_relative_density_sensor(relative_density_sensor))

        if tds_cf_config := config.get(CONF_TDS_CONVERSION_FACTOR):
            tds_cf_number = await number.new_number(
                tds_cf_config,
                min_value=0.01,
                max_value=1.0,
                step=0.01,
            )
            await cg.register_component(tds_cf_number, tds_cf_config)
            cg.add(tds_cf_number.set_ec_sensor(var))
            cg.add(var.set_tds_conversion_factor_number(tds_cf_number))

    elif sensor_type == "rtd":
        pass

    elif sensor_type == "orp":
        pass
