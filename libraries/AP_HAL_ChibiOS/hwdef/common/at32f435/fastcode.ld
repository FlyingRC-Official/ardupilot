        /* F435 Wing Mini starts at +96 KiB. EOPB0 = 0, 1 or 2 leaves
           32, 96 or 160 KiB of zero-wait application space respectively.
           Only reorder existing inputs. No KEEP, padding or RAM copies. */
        __f435_fast_start = .;

        /* Timebase, interrupt entry/exit, task dispatch and the 1.6 kHz IMU. */
        *(.text.Vector* .text.*_Handler .text.__port_* .text.memcpy .text.memset .text.memmove)
        *chcoreasm.o(.text)
        *hrt.o(.text.*)
        *chvt.o(.text.*)
        *chsys.o(.text.*)
        *chmtx.o(.text.*)
        *chschd.o(.text.*)
        *chthreads.o(.text.*)
        *chevents.o(.text.*)
        *chsem.o(.text.*)
        *hal_st*.o(.text.*)
        *system.cpp.*.o(.text.*micros* .text.*millis*)
        *AP_Vehicle.cpp.*.o(.text.*4loopEv*)
        *Scheduler.cpp.*.o(.text.*)
        *PerfInfo.cpp.*.o(.text.*)
        *Semaphores.cpp.*.o(.text.*)
        *stm32_dma.o(.text.*)
        *hal_spi*.o(.text.*)
        *shared_dma.cpp.*.o(.text.*lock*)
        *bouncebuffer.o(.text.*)
        *Device.cpp.*.o(.text.*bus_thread* .text.*adjust_timer* .text.*bouncebuffer* .text.*read_registers*)
        *SPIDevice.cpp.*.o(.text.*)
        *AP_InertialSensor_BMI270.cpp.*.o(.text.*read_fifo* .text.*read_registers* .text.*parse_*_frame*
                                        .text.*6update* .text.*fifo_reset*)
        *AP_InertialSensor_Backend.cpp.*.o(.text.*)
        *AP_InertialSensor.cpp.*.o(.text.*wait_for_sample* .text.*6updateEv* .text.*get_delta*
                                 .text.*calc_vibration* .text.*set_accel_peak* .text.*use_gyro* .text.*use_accel*)
        *AP_InertialSensor_tempcal.cpp.*.o(.text.*correct_* .text.*polynomial_eval*)
        *LowPassFilter*.cpp.*.o(.text.*5apply* .text.*5reset*)
        *NotchFilter.cpp.*.o(.text.*5apply* .text.*5reset*)
        *(.text._ZN2AP3insEv .text._ZN2AP4ahrsEv .text._ZN2AP4baroEv)
        __f435_imu_end = .;

        /* USB, UART and MAVLink. Keep the periodic scheduler and its helpers
           ahead of infrequent command handlers and parameter maintenance. */
        *hal_usb*.o(.text.*)
        *hal_serial*.o(.text.*)
        *hal_buffers.o(.text.*)
        *hal_queues.o(.text.*)
        /* At the 128 KiB cut, favour the byte queues, IRQ and periodic
           transfers over UART setup and configuration. */
        *RingBuffer.cpp.*.o(.text.*)
        *UARTDriver.cpp.*.o(.text.*_timer_tick* .text.*_irq* .text.*write_pending_bytes* .text.*tx_*)
        *UARTDriver.cpp.*.o(.text.*)
        *MissionItemProtocol.cpp.*.o(.text.*update*)
        *(.text._Z3gcsv .text._ZN2AP3gpsEv .text._ZN2AP7compassEv .text._ZN2AP7batteryEv)
        *GCS_FTP.cpp.*.o(.text.*get_last_send_ms*)
        *GCS.cpp.*.o(.text.*)
        *GCS_Plane.cpp.*.o(.text.*)
        *GCS_MAVLink.cpp.*.o(.text.*)
        *GCS_Param.cpp.*.o(.text.*)
        *GCS_Fence.cpp.*.o(.text.*)
        *GCS_Signing.cpp.*.o(.text.*)
        *GCS*.cpp.*.o(.text.*send_* .text.*update_* .text.*bucket* .text.*interval* .text.*deferred*
                      .text.*payload* .text.*overhead* .text.*available* .text.*txspace* .text.*heartbeat*
                      .text.*mavlink_msg_* .text.*stream* .text.*packet* .text.*statustext*
                      .text.*Bitmask* .text.*check_tasks* .text.*StatusTextQueue* .text.*mav_array_memcpy*
                      .text._ZNK* .text.*handle_message* .text.*handle_heartbeat*)
        *AP_Param.cpp.*.o(.text.*find* .text.*next* .text.*count* .text.*get_* .text.*copy*
                          .text.*token* .text.*scalar* .text.*cast* .text.*name* .text.*type*)
        *AP_GPS.cpp.*.o(.text.*send_mavlink_gps*)
        *AP_Compass_Calibration.cpp.*.o(.text.*send_mag_cal*)
        /* Unsplit compiler helpers include __popcountsi2 for GCS bitmasks. */
        *(.text)
        __f435_comms_end = .;

        /* Fixed-wing fast tasks, servo and PWM output. */
        ArduPlane/Plane.cpp.*.o(.text.*method_wrapper* .text.*ahrs_update* .text.*update_control_mode*
                                .text.*update_speed_height* .text.*update_fly_forward* .text.*update_current_loc*
                                .text.*flight_option_enabled*)
        ArduPlane/Attitude.cpp.*.o(.text.*)
        ArduPlane/mode.cpp.*.o(.text.*3runEv* .text.*6updateEv* .text.*reset_controllers*)
        ArduPlane/servos.cpp.*.o(.text.*)
        ArduPlane/mode_fbw*.cpp.*.o(.text.*3runEv* .text.*6updateEv*)
        ArduPlane/mode_manual.cpp.*.o(.text.*3runEv* .text.*6updateEv*)
        ArduPlane/mode_auto.cpp.*.o(.text.*3runEv* .text.*6updateEv*)
        ArduPlane/mode_stabilize.cpp.*.o(.text.*3runEv* .text.*6updateEv*)
        ArduPlane/mode_cruise.cpp.*.o(.text.*3runEv* .text.*6updateEv*)
        ArduPlane/mode_loiter.cpp.*.o(.text.*3runEv* .text.*6updateEv*)
        ArduPlane/mode_rtl.cpp.*.o(.text.*3runEv* .text.*6updateEv*)
        ArduPlane/radio.cpp.*.o(.text.*read_radio* .text.*failsafe* .text.*rudder_input*)
        *AP_FW_Controller.cpp.*.o(.text.*)
        *AP_RollController.cpp.*.o(.text.*)
        *AP_PitchController.cpp.*.o(.text.*)
        /* Put the output handoff before yaw control at the 192 KiB cut. */
        *SRV_Channel.cpp.*.o(.text.*set_output_pwm*)
        *RCOutput.cpp.*.o(.text.*push_local*)
        *AP_YawController.cpp.*.o(.text.*)
        *AP_SteerController.cpp.*.o(.text.*)
        *AC_PID.cpp.*.o(.text.*)
        *AP_TECS.cpp.*.o(.text.*update_50hz* .text.*_update_speedEf*)
        *RC_Channel*.cpp.*.o(.text.*read_input* .text.*pwm_to* .text.*norm_input* .text.*6updateEv*)
        *SRV_Channel*.cpp.*.o(.text.*pwm_from* .text.*output_ch* .text.*calc_pwm* .text.*output_scaled*
                              .text.*output_pwm* .text.*function_assigned* .text.*4cork* .text.*4push*
                              .text.*set_output_limit* .text.*set_slew_rate*)
        *RCOutput.cpp.*.o(.text.*5writeE* .text.*4pushE* .text.*trigger_groups* .text.*rcout_thread*)
        *hal_pwm*.o(.text.*Channel .text.pwmChangePeriod)
        *hal_pwm*.o(.text.*)
        *AP_Baro_SPL06.cpp.*.o(.text.*)
        *AP_Baro.cpp.*.o(.text.*6updateEv* .text.*get_climb_rate*)
        __f435_control_end = .;

        /* DCM, EKF3 prediction and common floating-point math. */
        *AP_AHRS.cpp.*.o(.text.*update* .text.*EKF_type* .text.*backend_for_type* .text.*estimates_for_type*
                         .text.*get_location* .text.*get_velocity_NED* .text.*airspeed_* .text.*get_EAS2TAS*
                         .text.*get_quaternion* .text.*send_ekf_status* .text.*try_set_common_origin*)
        *AP_AHRS_Backend.cpp.*.o(.text.*)
        *AP_AHRS_DCM.cpp.*.o(.text.*)
        *AP_AHRS_NavEKF3.cpp.*.o(.text.*)
        *AP_NavEKF3*.cpp.*.o(.text.*UpdateFilter* .text.*readIMUData* .text.*calcOutputStates*
                            .text.*UpdateStrapdown* .text.*correctDelta* .text.*controlFilterModes*
                            .text.*updateFilterStatus* .text.*ConstrainStates* .text.*ConstrainVariances*)
        *vector3.cpp.*.o(.text.*7Vector3IfE*)
        *matrix3.cpp.*.o(.text.*rotate* .text.*to_euler* .text.*from_euler* .text.*mul_transpose* .text.*mlERK*)
        *quaternion.cpp.*.o(.text.*rotation_matrix* .text.*normalize* .text.*6rotate* .text.*euler* .text.*mlERK*)
        *AP_Math.cpp.*.o(.text.*constrain* .text.*safe_* .text.*wrap_* .text.*is_equal* .text.*calc_lowpass_alpha*)
        *lib_a-?f_*sin.o(.text.*)
        *lib_a-?f_cos.o(.text.*)
        *lib_a-?f_*tan*.o(.text.*)
        *lib_a-?f_fm*.o(.text.*)
        *lib_a-ef_rem_pio2.o(.text.*)
        *AP_NavEKF3_core.cpp.*.o(.text.*CovariancePrediction*)
        /* Keep attitude, bias and velocity outputs with the prediction
           code instead of mixing them with pre-arm checks at 256 KiB. */
        *AP_NavEKF3_Outputs.cpp.*.o(.text.*getRotationBodyToNED* .text.*getEulerAngles* .text.*getQuaternion*
                                    .text.*getVelNED* .text.*getGyroBias* .text.*getAccelBias*
                                    .text.*getGPSLLH* .text.*getEkfControlLimits*)
        __f435_fast_end = .;

        /* Lower priority. Use remaining prefix space before the general
           wildcard. These may spill into normal Flash as features grow. */
        *RCInput.cpp.*.o(.text.*)
        *AP_RCProtocol.cpp.*.o(.text.*process_byte* .text.*new_input* .text.*check_added_uart*)
        *AP_RCProtocol_Backend.cpp.*.o(.text.*add_input* .text.*decode*)
        *AP_RCProtocol_CRSF.cpp.*.o(.text.*)
        *AP_RCProtocol_SBUS.cpp.*.o(.text.*)
        *AP_Baro_Backend.cpp.*.o(.text.*)
        *I2CDevice.cpp.*.o(.text.*transfer*)
        *hal_i2c*.o(.text.*)
        *AP_AHRS_View.cpp.*.o(.text.*)
        *AP_NavEKF3_Outputs.cpp.*.o(.text.*)

        /* The smaller Plane build has room for the position and height
           fusion path before the general wildcard. */
        *EKF_Buffer.cpp.*.o(.text.*4pushE*)
        *AP_NavEKF3_Measurements.cpp.*.o(.text.*readBaroData*)
        *AP_NavEKF3_PosVelFusion.cpp.*.o(.text.*SelectVelPosFusion* .text.*selectHeightForFusion* .text.*FuseVelPosNED*)
