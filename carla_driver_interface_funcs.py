"""مولّد تلقائياً — مكتبة carla_driver_interface لـ APL.

مكتبة carla_driver_interface للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية carla_driver_interface، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CARLA_DRIVER_INTERFACE_FUNCS = {
    "كارلا_دريفير_ينتيرفاك_الباسيم_افتراضي_كونتيكست_دير": "carla_driver_interface.alpasim.default_context_dir",
    "كارلا_دريفير_ينتيرفاك_الباسيم_اكتب_بويلد_كونتيكست": "carla_driver_interface.alpasim.write_build_context",
    "كارلا_دريفير_ينتيرفاك_الباسيم_اكتب_ويزارد_إعداد": "carla_driver_interface.alpasim.write_wizard_config",
    "كارلا_دريفير_ينتيرفاك_الباسيم_بارس_بوليسي_ارجس": "carla_driver_interface.alpasim.parse_policy_args",
    "كارلا_دريفير_ينتيرفاك_الباسيم_بارس_بينهول": "carla_driver_interface.alpasim.parse_pinhole",
    "كارلا_دريفير_ينتيرفاك_الباسيم_بارس_كاميرا": "carla_driver_interface.alpasim.parse_camera",
    "كارلا_دريفير_ينتيرفاك_الباسيم_بويلد_يماج": "carla_driver_interface.alpasim.build_image",
    "كارلا_دريفير_ينتيرفاك_الباسيم_بينهول_كاميرا": "carla_driver_interface.alpasim.PinholeCamera",
    "كارلا_دريفير_ينتيرفاك_الباسيم_بينهول_كاميرا_روتاتيون_كسيزو": "carla_driver_interface.alpasim.PinholeCamera.rotation_xyzw",
    "كارلا_دريفير_ينتيرفاك_الباسيم_بينهول_كاميرا_يكسترا_كاميرا": "carla_driver_interface.alpasim.PinholeCamera.extra_camera",
    "كارلا_دريفير_ينتيرفاك_الباسيم_ريندير_دوكيرفيل": "carla_driver_interface.alpasim.render_dockerfile",
    "كارلا_دريفير_ينتيرفاك_الباسيم_كاميرا_وفيريد": "carla_driver_interface.alpasim.CameraOverride",
    "كارلا_دريفير_ينتيرفاك_الباسيم_ويزارد_دريفير_إعداد": "carla_driver_interface.alpasim.WizardDriverConfig",
    "كارلا_دريفير_ينتيرفاك_الباسيم_ويزارد_دريفير_إعداد_فيليس": "carla_driver_interface.alpasim.WizardDriverConfig.files",
    "كارلا_دريفير_ينتيرفاك_الباسيم_ويزارد_دريفير_إعداد_كوماند": "carla_driver_interface.alpasim.WizardDriverConfig.command",
    "كارلا_دريفير_ينتيرفاك_الباسيم_يماج_سبيك": "carla_driver_interface.alpasim.ImageSpec",
    "كارلا_دريفير_ينتيرفاك_الباسيم_يماج_سبيك_ريكويريمينت_فور_سيلف": "carla_driver_interface.alpasim.ImageSpec.requirement_for_self",
    "كارلا_دريفير_ينتيرفاك_بروتوكول_باك_ديبوج_معلومات": "carla_driver_interface.protocol.pack_debug_info",
    "كارلا_دريفير_ينتيرفاك_بروتوكول_باك_رينديرير_بيانات": "carla_driver_interface.protocol.pack_renderer_data",
    "كارلا_دريفير_ينتيرفاك_بروتوكول_باك_ليدار_سويب": "carla_driver_interface.protocol.pack_lidar_sweep",
    "كارلا_دريفير_ينتيرفاك_بروتوكول_تشانيل_خيارات": "carla_driver_interface.protocol.channel_options",
    "كارلا_دريفير_ينتيرفاك_بروتوكول_ديكود_ليدار_بوينتس": "carla_driver_interface.protocol.decode_lidar_points",
    "كارلا_دريفير_ينتيرفاك_بروتوكول_ونباك_ديبوج_معلومات": "carla_driver_interface.protocol.unpack_debug_info",
    "كارلا_دريفير_ينتيرفاك_بروتوكول_ونباك_رينديرير_بيانات": "carla_driver_interface.protocol.unpack_renderer_data",
    "كارلا_دريفير_ينتيرفاك_بروتوكول_ونباك_ليدار_بوينتس": "carla_driver_interface.protocol.unpack_lidar_points",
    "كارلا_دريفير_ينتيرفاك_بوليسيس_حمّل_بوليسي": "carla_driver_interface.policies.load_policy",
    "كارلا_دريفير_ينتيرفاك_بوليسيس_راوت_فولوير_راوت_فولوير_بوليسي": "carla_driver_interface.policies.route_follower.RouteFollowerPolicy",
    "كارلا_دريفير_ينتيرفاك_بوليسيس_راوت_فولوير_راوت_فولوير_بوليسي_دريف": "carla_driver_interface.policies.route_follower.RouteFollowerPolicy.drive",
    "كارلا_دريفير_ينتيرفاك_بوليسيس_كونستانت_سبيد_كونستانت_سبيد_بوليسي": "carla_driver_interface.policies.constant_speed.ConstantSpeedPolicy",
    "كارلا_دريفير_ينتيرفاك_بوليسيس_كونستانت_سبيد_كونستانت_سبيد_بوليسي_دريف": "carla_driver_interface.policies.constant_speed.ConstantSpeedPolicy.drive",
    "كارلا_دريفير_ينتيرفاك_بوليلين_أقصى_كورفاتور": "carla_driver_interface.polyline.max_curvature",
    "كارلا_دريفير_ينتيرفاك_بوليلين_ارك_لينجثس": "carla_driver_interface.polyline.arc_lengths",
    "كارلا_دريفير_ينتيرفاك_بوليلين_سيجمينت_هيدينج": "carla_driver_interface.polyline.segment_heading",
    "كارلا_دريفير_ينتيرفاك_بوليلين_عينة": "carla_driver_interface.polyline.sample",
    "كارلا_دريفير_ينتيرفاك_بوليلين_هيدينجس": "carla_driver_interface.polyline.headings",
    "كارلا_دريفير_ينتيرفاك_ت_4_سين_T_4_سين_دريفير": "carla_driver_interface.t4_scene.T4SceneDriver",
    "كارلا_دريفير_ينتيرفاك_ت_4_سين_T_4_سين_دريفير_دريف": "carla_driver_interface.t4_scene.T4SceneDriver.drive",
    "كارلا_دريفير_ينتيرفاك_ت_4_سين_T_4_سين_دريفير_سين": "carla_driver_interface.t4_scene.T4SceneDriver.scene",
    "كارلا_دريفير_ينتيرفاك_ت_4_سين_T_4_سين_دريفير_عند_سيسيون_أغلق": "carla_driver_interface.t4_scene.T4SceneDriver.on_session_close",
    "كارلا_دريفير_ينتيرفاك_ت_4_سين_T_4_سين_دريفير_عند_سيسيون_بدء": "carla_driver_interface.t4_scene.T4SceneDriver.on_session_start",
    "كارلا_دريفير_ينتيرفاك_ت_4_سين_T_4_سين_دريفير_نتيجة": "carla_driver_interface.t4_scene.T4SceneDriver.result",
    "كارلا_دريفير_ينتيرفاك_ت_4_سين_سين_بروتو": "carla_driver_interface.t4_scene.scene_proto",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_بودي_إلى_وبتيكال": "carla_driver_interface.geometry.body_to_optical",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_بوس": "carla_driver_interface.geometry.Pose",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_بوس_إلى_بروتو": "carla_driver_interface.geometry.Pose.to_proto",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_بوس_إلى_بروتو_عند_وقت": "carla_driver_interface.geometry.Pose.to_proto_at_time",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_بوس_اس_ماتريكس": "carla_driver_interface.geometry.Pose.as_matrix",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_بوس_ترانسفورم_بوينتس": "carla_driver_interface.geometry.Pose.transform_points",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_بوس_فروم_اكسيس_انجل": "carla_driver_interface.geometry.Pose.from_axis_angle",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_بوس_فروم_بروتو": "carla_driver_interface.geometry.Pose.from_proto",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_بوس_فروم_روتاتيون": "carla_driver_interface.geometry.Pose.from_rotation",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_بوس_فروم_كسيز_ياو": "carla_driver_interface.geometry.Pose.from_xyz_yaw",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_بوس_يدينتيتي": "carla_driver_interface.geometry.Pose.identity",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_بوس_ينفيرس": "carla_driver_interface.geometry.Pose.inverse",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_تراجيكتوري": "carla_driver_interface.geometry.Trajectory",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_تراجيكتوري_ألحق": "carla_driver_interface.geometry.Trajectory.append",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_تراجيكتوري_إلى_بروتو": "carla_driver_interface.geometry.Trajectory.to_proto",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_تراجيكتوري_ترانسفورم": "carla_driver_interface.geometry.Trajectory.transform",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_تراجيكتوري_فروم_بروتو": "carla_driver_interface.geometry.Trajectory.from_proto",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_تراجيكتوري_يمبتي": "carla_driver_interface.geometry.Trajectory.empty",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_تراجيكتوري_ينتيربولات": "carla_driver_interface.geometry.Trajectory.interpolate",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_وبتيكال_إلى_بودي": "carla_driver_interface.geometry.optical_to_body",
    "كارلا_دريفير_ينتيرفاك_جيوميتري_ويبوينتس_إلى_بروتو": "carla_driver_interface.geometry.waypoints_to_proto",
    "كارلا_دريفير_ينتيرفاك_دريفير_أساس_دريفير": "carla_driver_interface.driver.BaseDriver",
    "كارلا_دريفير_ينتيرفاك_دريفير_أساس_دريفير_دريف": "carla_driver_interface.driver.BaseDriver.drive",
    "كارلا_دريفير_ينتيرفاك_دريفير_أساس_دريفير_عند_جراوند_تروث": "carla_driver_interface.driver.BaseDriver.on_ground_truth",
    "كارلا_دريفير_ينتيرفاك_دريفير_أساس_دريفير_عند_راوت": "carla_driver_interface.driver.BaseDriver.on_route",
    "كارلا_دريفير_ينتيرفاك_دريفير_أساس_دريفير_عند_سيسيون_أغلق": "carla_driver_interface.driver.BaseDriver.on_session_close",
    "كارلا_دريفير_ينتيرفاك_دريفير_أساس_دريفير_عند_سيسيون_بدء": "carla_driver_interface.driver.BaseDriver.on_session_start",
    "كارلا_دريفير_ينتيرفاك_دريفير_أساس_دريفير_عند_فرام": "carla_driver_interface.driver.BaseDriver.on_frame",
    "كارلا_دريفير_ينتيرفاك_دريفير_أساس_دريفير_عند_يجوموتيون": "carla_driver_interface.driver.BaseDriver.on_egomotion",
    "كارلا_دريفير_ينتيرفاك_دريفير_تورن_ينديكاتور": "carla_driver_interface.driver.TurnIndicator",
    "كارلا_دريفير_ينتيرفاك_دريفير_دريف_كونتيكست": "carla_driver_interface.driver.DriveContext",
    "كارلا_دريفير_ينتيرفاك_دريفير_دريف_كونتيكست_إيقاف_أسطر": "carla_driver_interface.driver.DriveContext.stop_lines",
    "كارلا_دريفير_ينتيرفاك_دريفير_دريف_نتيجة": "carla_driver_interface.driver.DriveResult",
    "كارلا_دريفير_ينتيرفاك_دريفير_سيسيون_حالة": "carla_driver_interface.driver.SessionState",
    "كارلا_دريفير_ينتيرفاك_دريفير_سيسيون_حالة_سبيد_مبس": "carla_driver_interface.driver.SessionState.speed_mps",
    "كارلا_دريفير_ينتيرفاك_دريفير_سيسيون_حالة_لاتيست_بوس": "carla_driver_interface.driver.SessionState.latest_pose",
    "كارلا_دريفير_ينتيرفاك_دريفير_سيسيون_حالة_لاتيست_ديناميك_حالة": "carla_driver_interface.driver.SessionState.latest_dynamic_state",
    "كارلا_دريفير_ينتيرفاك_دريفير_سيسيون_حالة_لاتيست_فرام": "carla_driver_interface.driver.SessionState.latest_frame",
    "كارلا_دريفير_ينتيرفاك_دريفير_كاميرا_فرام": "carla_driver_interface.driver.CameraFrame",
    "كارلا_دريفير_ينتيرفاك_دريفير_كاميرا_فرام_اس_اري": "carla_driver_interface.driver.CameraFrame.as_array",
    "كارلا_دريفير_ينتيرفاك_دريفير_ليدار_فرام": "carla_driver_interface.driver.LidarFrame",
    "كارلا_دريفير_ينتيرفاك_دريفير_ليدار_فرام_اس_اري": "carla_driver_interface.driver.LidarFrame.as_array",
    "كارلا_دريفير_ينتيرفاك_دريفير_ليدار_فرام_فروم_بروتو": "carla_driver_interface.driver.LidarFrame.from_proto",
    "كارلا_دريفير_ينتيرفاك_سيرفير_بويلد_سيرفير": "carla_driver_interface.server.build_server",
    "كارلا_دريفير_ينتيرفاك_سيرفير_بيند_ادريس": "carla_driver_interface.server.bind_address",
    "كارلا_دريفير_ينتيرفاك_سيرفير_سيرفينج": "carla_driver_interface.server.serving",
    "كارلا_دريفير_ينتيرفاك_سيرفير_شغّل_سيرفير": "carla_driver_interface.server.run_server",
    "كارلا_دريفير_ينتيرفاك_سيرفيك_يجودريفير_سيرفيسير": "carla_driver_interface.service.EgodriverServicer",
    "كارلا_دريفير_ينتيرفاك_سيرفيك_يجودريفير_سيرفيسير_أغلق_سيسيون": "carla_driver_interface.service.EgodriverServicer.close_session",
    "كارلا_دريفير_ينتيرفاك_سيرفيك_يجودريفير_سيرفيسير_بدء_سيسيون": "carla_driver_interface.service.EgodriverServicer.start_session",
    "كارلا_دريفير_ينتيرفاك_سيرفيك_يجودريفير_سيرفيسير_جلب_فيرسيون": "carla_driver_interface.service.EgodriverServicer.get_version",
    "كارلا_دريفير_ينتيرفاك_سيرفيك_يجودريفير_سيرفيسير_جلب_فيهيكل_كوماند": "carla_driver_interface.service.EgodriverServicer.get_vehicle_command",
    "كارلا_دريفير_ينتيرفاك_سيرفيك_يجودريفير_سيرفيسير_دريف": "carla_driver_interface.service.EgodriverServicer.drive",
    "كارلا_دريفير_ينتيرفاك_سيرفيك_يجودريفير_سيرفيسير_سوبميت_راوت": "carla_driver_interface.service.EgodriverServicer.submit_route",
    "كارلا_دريفير_ينتيرفاك_سيرفيك_يجودريفير_سيرفيسير_سوبميت_ريكوردينج_جراوند_تروث": "carla_driver_interface.service.EgodriverServicer.submit_recording_ground_truth",
    "كارلا_دريفير_ينتيرفاك_سيرفيك_يجودريفير_سيرفيسير_سوبميت_يجوموتيون_وبسيرفاتيون": "carla_driver_interface.service.EgodriverServicer.submit_egomotion_observation",
    "كارلا_دريفير_ينتيرفاك_سيرفيك_يجودريفير_سيرفيسير_سوبميت_يماج_وبسيرفاتيون": "carla_driver_interface.service.EgodriverServicer.submit_image_observation",
    "كارلا_دريفير_ينتيرفاك_كلي_مين": "carla_driver_interface.cli.main",
    "كارلا_دريفير_ينتيرفاك_كونتراكت_اقرأ_ريفيسيون": "carla_driver_interface.contract.read_revision",
    "كارلا_دريفير_ينتيرفاك_كونتراكت_كاميرا_إلى_ريفيسيون": "carla_driver_interface.contract.camera_to_revision",
    "كارلا_دريفير_ينتيرفاك_كونتراكت_كاميراس_إلى_ريفيسيون": "carla_driver_interface.contract.cameras_to_revision",
    "كارلا_دريفير_ينتيرفاك_كونتراكت_كلينت_ريفيسيون": "carla_driver_interface.contract.client_revision",
    "كارلا_دريفير_ينتيرفاك_كونتراكت_كونتراكت_خطأ": "carla_driver_interface.contract.ContractError",
    "كارلا_دريفير_ينتيرفاك_كونتراكت_كونتراكت_ميتاداتا": "carla_driver_interface.contract.contract_metadata",
    "كارلا_دريفير_ينتيرفاك_كونتراكت_نيجوتيات": "carla_driver_interface.contract.negotiate",
    "كارلا_دريفير_ينتيرفاك_هدماب_إيقاف_سطر": "carla_driver_interface.hdmap.StopLine",
    "كارلا_دريفير_ينتيرفاك_هدماب_طبّق_فيليس": "carla_driver_interface.hdmap.MapFiles",
    "كارلا_دريفير_ينتيرفاك_هدماب_طبّق_فيليس_إيقاف_أسطر": "carla_driver_interface.hdmap.MapFiles.stop_lines",
    "كارلا_دريفير_ينتيرفاك_هدماب_طبّق_فيليس_افتح": "carla_driver_interface.hdmap.MapFiles.open",
    "كارلا_دريفير_ينتيرفاك_هدماب_طبّق_فيليس_دريفابل_يكستينت": "carla_driver_interface.hdmap.MapFiles.drivable_extent",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_تشانيل": "carla_driver_interface.inprocess.InProcessChannel",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_تشانيل_2": "carla_driver_interface.inprocess.in_process_channel",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_تشانيل_أضف_جينيريك_ربك_هاندليرس": "carla_driver_interface.inprocess.InProcessChannel.add_generic_rpc_handlers",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_تشانيل_أضف_ريجيستيريد_ميثود_هاندليرس": "carla_driver_interface.inprocess.InProcessChannel.add_registered_method_handlers",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_تشانيل_أغلق": "carla_driver_interface.inprocess.InProcessChannel.close",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_تشانيل_تدفق_تدفق": "carla_driver_interface.inprocess.InProcessChannel.stream_stream",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_تشانيل_تدفق_وناري": "carla_driver_interface.inprocess.InProcessChannel.stream_unary",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_تشانيل_سوبسكريب": "carla_driver_interface.inprocess.InProcessChannel.subscribe",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_تشانيل_وناري_تدفق": "carla_driver_interface.inprocess.InProcessChannel.unary_stream",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_تشانيل_وناري_وناري": "carla_driver_interface.inprocess.InProcessChannel.unary_unary",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_تشانيل_ونسوبسكريب": "carla_driver_interface.inprocess.InProcessChannel.unsubscribe",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ": "carla_driver_interface.inprocess.InProcessRpcError",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_أضف_دون_رد_نداء": "carla_driver_interface.inprocess.InProcessRpcError.add_done_callback",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_أضف_رد_نداء": "carla_driver_interface.inprocess.InProcessRpcError.add_callback",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_استثناء": "carla_driver_interface.inprocess.InProcessRpcError.exception",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_تراسيباك": "carla_driver_interface.inprocess.InProcessRpcError.traceback",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_تريلينج_ميتاداتا": "carla_driver_interface.inprocess.InProcessRpcError.trailing_metadata",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_دون": "carla_driver_interface.inprocess.InProcessRpcError.done",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_ديبوج_خطأ_نص": "carla_driver_interface.inprocess.InProcessRpcError.debug_error_string",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_ديتيلس": "carla_driver_interface.inprocess.InProcessRpcError.details",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_رونينج": "carla_driver_interface.inprocess.InProcessRpcError.running",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_كانسيل": "carla_driver_interface.inprocess.InProcessRpcError.cancel",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_كانسيليد": "carla_driver_interface.inprocess.InProcessRpcError.cancelled",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_كود": "carla_driver_interface.inprocess.InProcessRpcError.code",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_نتيجة": "carla_driver_interface.inprocess.InProcessRpcError.result",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_هل_اكتيف": "carla_driver_interface.inprocess.InProcessRpcError.is_active",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_وقت_ريمينينج": "carla_driver_interface.inprocess.InProcessRpcError.time_remaining",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_ين_بروسيس_ربك_خطأ_ينيتيال_ميتاداتا": "carla_driver_interface.inprocess.InProcessRpcError.initial_metadata",
}

CARLA_DRIVER_INTERFACE_CONSTS = {
    "كارلا_دريفير_ينتيرفاك_الباسيم_افتراضي_BASE_IMAGE": "carla_driver_interface.alpasim.DEFAULT_BASE_IMAGE",
    "كارلا_دريفير_ينتيرفاك_الباسيم_افتراضي_PORT": "carla_driver_interface.alpasim.DEFAULT_PORT",
    "كارلا_دريفير_ينتيرفاك_الباسيم_الباسيم_اوتبوت_DIR": "carla_driver_interface.alpasim.ALPASIM_OUTPUT_DIR",
    "كارلا_دريفير_ينتيرفاك_الباسيم_بوليسي_ARGS_ENV": "carla_driver_interface.alpasim.POLICY_ARGS_ENV",
    "كارلا_دريفير_ينتيرفاك_الباسيم_بوليسي_ENV": "carla_driver_interface.alpasim.POLICY_ENV",
    "كارلا_دريفير_ينتيرفاك_بروتوكول_LIDAR_POINT_كولومنس": "carla_driver_interface.protocol.LIDAR_POINT_COLUMNS",
    "كارلا_دريفير_ينتيرفاك_بروتوكول_MAX_ميساج_BYTES": "carla_driver_interface.protocol.MAX_MESSAGE_BYTES",
    "كارلا_دريفير_ينتيرفاك_بروتوكول_الباسيم_REV": "carla_driver_interface.protocol.ALPASIM_REV",
    "كارلا_دريفير_ينتيرفاك_بروتوكول_يجودريفير_سيرفيك_FULL_NAME": "carla_driver_interface.protocol.EGODRIVER_SERVICE_FULL_NAME",
    "كارلا_دريفير_ينتيرفاك_ت_4_سين_T4_MAP_فورمات": "carla_driver_interface.t4_scene.T4_MAP_FORMAT",
    "كارلا_دريفير_ينتيرفاك_ت_4_سين_TYPE_تشيكينج": "carla_driver_interface.t4_scene.TYPE_CHECKING",
    "كارلا_دريفير_ينتيرفاك_دريفير_تورن_ينديكاتور_NO_كوماند": "carla_driver_interface.driver.TurnIndicator.NO_COMMAND",
    "كارلا_دريفير_ينتيرفاك_دريفير_تورن_ينديكاتور_ديسابل": "carla_driver_interface.driver.TurnIndicator.DISABLE",
    "كارلا_دريفير_ينتيرفاك_دريفير_تورن_ينديكاتور_ينابل_LEFT": "carla_driver_interface.driver.TurnIndicator.ENABLE_LEFT",
    "كارلا_دريفير_ينتيرفاك_دريفير_تورن_ينديكاتور_ينابل_RIGHT": "carla_driver_interface.driver.TurnIndicator.ENABLE_RIGHT",
    "كارلا_دريفير_ينتيرفاك_سيرفيك_الباسيم_REV": "carla_driver_interface.service.ALPASIM_REV",
    "كارلا_دريفير_ينتيرفاك_سيرفيك_كونتراكت_ريفيسيون": "carla_driver_interface.service.CONTRACT_REVISION",
    "كارلا_دريفير_ينتيرفاك_سيرفيك_ليجاسي_ريفيسيون": "carla_driver_interface.service.LEGACY_REVISION",
    "كارلا_دريفير_ينتيرفاك_كلي_افتراضي_BASE_IMAGE": "carla_driver_interface.cli.DEFAULT_BASE_IMAGE",
    "كارلا_دريفير_ينتيرفاك_كلي_بوليسي_ARGS_ENV": "carla_driver_interface.cli.POLICY_ARGS_ENV",
    "كارلا_دريفير_ينتيرفاك_كلي_بوليسي_ENV": "carla_driver_interface.cli.POLICY_ENV",
    "كارلا_دريفير_ينتيرفاك_كونتراكت_كونتراكت_ريفيسيون": "carla_driver_interface.contract.CONTRACT_REVISION",
    "كارلا_دريفير_ينتيرفاك_كونتراكت_ليجاسي_ريفيسيون": "carla_driver_interface.contract.LEGACY_REVISION",
    "كارلا_دريفير_ينتيرفاك_كونتراكت_ميتاداتا_KEY": "carla_driver_interface.contract.METADATA_KEY",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_MAX_ميساج_BYTES": "carla_driver_interface.inprocess.MAX_MESSAGE_BYTES",
    "كارلا_دريفير_ينتيرفاك_ينبروسيس_PEER": "carla_driver_interface.inprocess.PEER",
}

IMPORT_MODULES = ['carla_driver_interface', 'carla_driver_interface.alpasim', 'carla_driver_interface.cli', 'carla_driver_interface.contract', 'carla_driver_interface.driver', 'carla_driver_interface.geometry', 'carla_driver_interface.hdmap', 'carla_driver_interface.inprocess', 'carla_driver_interface.policies', 'carla_driver_interface.policies.constant_speed', 'carla_driver_interface.policies.route_follower', 'carla_driver_interface.polyline', 'carla_driver_interface.protocol', 'carla_driver_interface.server', 'carla_driver_interface.service', 'carla_driver_interface.t4_scene']
IMPORT_CHECK = r"(?<![\w.])(?:carla_driver_interface)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CARLA_DRIVER_INTERFACE_HELP = [
    "# carla_driver_interface - مكتبة carla_driver_interface للغة APL",
]

_CARLA_DRIVER_INTERFACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _carla_driver_interface_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CARLA_DRIVER_INTERFACE_CONSTS:
        return CARLA_DRIVER_INTERFACE_CONSTS[word]
    if word in CARLA_DRIVER_INTERFACE_FUNCS:
        return CARLA_DRIVER_INTERFACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CARLA_DRIVER_INTERFACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CARLA_DRIVER_INTERFACE_TOKEN.sub(_carla_driver_interface_replace, text)
