---
source: https://partner.steamgames.com/doc/steamhardware/steamframe/compat/perf_criteria
timestamp: 2026-12-08
title: steamhardware_steamframe_compat_perf_criteria.md
---

Performance Assessment Overlay (VR titles)
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steam Hardware](https://partner.steamgames.com/doc/steamhardware) > [Steam Frame](https://partner.steamgames.com/doc/steamhardware/steamframe) > [Steam Frame Standalone Compatibility Review Process](https://partner.steamgames.com/doc/steamhardware/steamframe/compat) > [Performance Assessment Overlay (VR titles)](https://partner.steamgames.com/doc/steamhardware/steamframe/compat/perf_criteria)
To help evaluate how your VR title is doing with regards to the [Frame Compatibility Checklist](https://partner.steamgames.com/doc/steamframe/compat#FrameCompatibilityChecklist), SteamVR offers a **Performance Assessment** overlay that measures resolution and frame rate.
##  Enabling the overlay
You can turn on the in-headset performance assessment by opening the SteamVR Dashboard, toggling **Advanced Settings** (bottom left corner) to **Show** , then head to the **Developer** tab and enable **Draw Performance Assessment in Headset**.  
  
![Enabling the Performance Assessment overlay](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/perf_criteria_enable.png)  
  
With this option enabled, SteamVR also shows the [Performance Graph](https://partner.steamgames.com/doc/steamframe/debugging#PerformanceGraph). However, the **Performance Assessment** section of the overlay is only displayed while a VR title is running.  
  
After exiting a VR title, the **Performance Assessment** section of the overlay remains visible for up to 30 seconds with the current results, even if a VR title is launched immediately.
##  Interpreting the overlay
  
The **Performance Assessment** section of the overlay is shown near the **Performance Graph**.  
  
![A look at the Performance Assessment overlay](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/perf_criteria_overlay.png)  
  
On the right side of the **Performance Graph** , the **Application Name** and **Steam Application ID** are displayed.  
Immediately above the **Performance Graph** , the **Status** is displayed and may be one of the following values:  
  
  
| **VERIFIED**  | Performance and resolution are satisfactory to receive the ![Verified badge](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/verified_18.png) **Verified** badge (subject to meeting the other requirements for the badge).  |  
| --- | --- |  
| **PLAYABLE**  | Performance is satisfactory, however the resolution is only adequate to receive the ![Playable badge](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/playable_18.png) **Playable** badge (subject to meeting the other requirements for the badge).  |  
| **UNSUPPORTED**  | Performance and/or resolution are not adequate.  |  
| **PENDING**  | SteamVR is still collecting data to evaluate performance. This transient state typically lasts a few seconds.  |  
##  Additional information for **VERIFIED/PLAYABLE**
  
Next to the **VERIFIED/PLAYABLE** status, the **Average Frame Time** (in milliseconds) is displayed. This average is a rolling window of the last 32 frames. Next to the it, the **Target Frame Time** (in milliseconds) is displayed. The target is calculated based on the minimum required display refresh rate and includes the required headroom for SteamVR.  
  
**Additional warnings** are displayed if the game is not submitting depth buffers and motion vectors. _These criteria do not affect the assignment of a badge for your title. We strongly recommend submitting both motion vector and depth suitable for reprojection. This will not automatically throttle your application, but will enable users to optionally run at higher refresh rates using improved reprojection techniques._  
  
The depth and motion vectors shall be passed with the OpenVR or OpenXR API below.  
  
  
| OpenVR (Depth-assisted reprojection)  |  [IVRCompositor::Submit](https://github.com/ValveSoftware/openvr/wiki/IVRCompositor::Submit) with [VRTextureWithPoseAndDepth_t](https://github.com/ValveSoftware/openvr/blob/v2.15.6/headers/openvr.h#L191)  |  
| --- | --- |  
| OpenVR (Depth+Motion-assisted reprojection)  |  [IVRCompositor::Submit](https://github.com/ValveSoftware/openvr/wiki/IVRCompositor::Submit) with [VRTextureWithMotion_t](https://github.com/ValveSoftware/openvr/blob/v2.15.6/headers/openvr.h#L202)  |  
| OpenXR (Depth-assisted reprojection)  | [XR_KHR_composition_layer_depth](https://registry.khronos.org/OpenXR/specs/1.0/man/html/XR_KHR_composition_layer_depth.html)  |  
| OpenXR (Depth+Motion-assisted reprojection) Vendor-agnostic  | [XR_EXT_frame_synthesis](https://registry.khronos.org/OpenXR/specs/1.1/man/html/XR_EXT_frame_synthesis.html)  |  
| OpenXR (Depth+Motion-assisted reprojection) Oculus  | [XR_FB_space_warp](https://registry.khronos.org/OpenXR/specs/1.0/man/html/XR_FB_space_warp.html)  |  
  
You can visualize the depth or motion vectors submitted by using the [Draw Performance Assessment Game Textures in Headset](https://partner.steamgames.com/doc/steamframe/debugging#GameTextures) option.
##  Additional information for **UNSUPPORTED**
  
If the VR title renders at a resolution that is too low, it will be indicated with the **resolution is below [...]** message. If the game uses dynamic resolution, this condition uses the minimum resolution observed frame-to-frame.  
  
If the performance is not adequate, it will be indicated with the **frame time > [...]** message. The target is calculated based on the minimum required display refresh rate and includes the required headroom for SteamVR. A low-pass filter is used to provide a certain amount of forgiveness to the application: a single frame time above the threshold will not cause a failure, the filter looks for repeated excursions above the threshold. To help troubleshoot transient frame time issues with your game, you can look at the **perfcriteria.txt** file in the SteamVR logs folder (**/home/steamos/.local/share/Steam/logs** , or accessible through the alias **cdl** from a shell). The first 2 lines recapitulate the Application Name, Steam Application ID, target frame time, effective resolution, etc. The rest of the file is a list of frame times leading to the violation of the threshold set with the target frame time. This data is helpful to pick up rapid frame time oscillations that may not be visible on the overlay.  
  
An **additional warning** is displayed if the game is using a resolution greater than the recommended resolution. If the game uses dynamic resolution, this condition uses the maximum resolution observed frame-to-frame.  
  
SteamVR specifies the recommended resolution with the OpenVR or OpenXR API below.   
  
  
| OpenVR  | [IVRSystem::GetRecommendedRenderTargetSize](https://github.com/ValveSoftware/openvr/wiki/IVRSystem%3A%3AGetRecommendedRenderTargetSize)  |  
| --- | --- |  
| OpenXR  | [xrEnumerateViewConfigurationViews](https://registry.khronos.org/OpenXR/specs/1.0/man/html/xrEnumerateViewConfigurationViews.html)  |  
##  Clearing transient conditions
  
If a transient condition (eg: a loading screen that slows the rendering) or a well-understood issue is causing the overlay to mark the game as **UNSUPPORTED** , it is useful to clear this status on the overlay and resume evaluation.  
  
This can be done by bringing up the SteamVR **Now Playing** screen, then selecting **Clear Performance Assessment Status**.  
  
![perf_criteria_clear.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/perf_criteria_clear.png)
