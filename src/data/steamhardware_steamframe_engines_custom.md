---
source: https://partner.steamgames.com/doc/steamhardware/steamframe/engines/custom
timestamp: 2026-12-08
title: steamhardware_steamframe_engines_custom.md
---

Custom Engines
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steam Hardware](https://partner.steamgames.com/doc/steamhardware) > [Steam Frame](https://partner.steamgames.com/doc/steamhardware/steamframe) > [OpenXR Game Engine Integrations](https://partner.steamgames.com/doc/steamhardware/steamframe/engines) > [Custom Engines](https://partner.steamgames.com/doc/steamhardware/steamframe/engines/custom)
Custom engines are welcome to build for a wide range of platforms with the large variety of compatibility tools Steam now has available but we recommend either targeting Android 10 or Linux Arm64.  
  
First, make sure you have turned on Developer Mode as described in the [steamframe/setup](https://partner.steamgames.com/doc/steamframe/setup) this will let you deploy to the headset.  
  
We recommend using OpenXR for development, but if you instead want to use OpenVR you can get the header and appropriate libopenvr_api.so from [our SDK here](https://github.com/ValveSoftware/openvr).  
  
Android development is pretty straight forward with the exception of needing to launch Lepton Development and connect via adb before deploying to the headset.  
  
For Linux ARM64 development we recommend using the SteamOS Devkit Client. You can find more information about this in the on the [steamframe/loadgames](https://partner.steamgames.com/doc/steamframe/loadgames) page.
##  Steam Frame Controllers
By default the controllers will show up to your games as emulating Oculus Touch, so you can bind to those controls and it will work. If you would like to bind to Frame Controller specific buttons or have Frame Controller specific offsets you can use the Steam Frame Controller OpenXR Interaction Profile or use the Frame Controller OpenVR Controller type: **frame_controller**.
##  OpenXR
See [Steam Frame Input](https://partner.steamgames.com/doc/steamhardware/steamframe/input) for details.
##  Foveated Rendering
SteamVR supports the following recommended OpenXR extensions:  

  * [XR_FB_foveation](https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html#XR_FB_foveation)  

  * [XR_FB_foveation_configuration](https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html#XR_FB_foveation_configuration)  

  * [XR_FB_foveation_vulkan](https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html#XR_FB_foveation_vulkan)  

  * [XR_FB_swapchain_update_state](https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html#XR_FB_swapchain_update_state)  

  * [XR_META_foveation_eye_tracked](https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html#XR_META_foveation_eye_tracked)  

  * [XR_META_vulkan_swapchain_create_info](https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html#XR_META_vulkan_swapchain_create_info)


##  Eye Tracking
Our current support for eye tracking uses the **XR_EXT_eye_gaze_interaction** OpenXR extension. You can find details about that on the [OpenXR spec site here](https://registry.khronos.org/OpenXR/specs/1.0/html/xrspec.html#XR_EXT_eye_gaze_interaction).
##  Steamworks SDK
Releases of the [Steamworks SDK](https://partner.steamgames.com/doc/sdk) starting with version 1.63 have included libraries that will let it work on Android ARM64 and Linux ARM64.
##  Deploying binaries
The [SteamOS Devkit Client](https://partner.steamgames.com/doc/steamframe/loadgames) provides an easy interface to repeatedly deploy APKs, Linux binaries, and Windows binaries.
##  Deploying APKs manually
Building to Steam Frame is similar to building to other standalone headsets or mobile devices using adb. Refer to this article to get started: [steamframe/adb_lepton](https://partner.steamgames.com/doc/steamframe/adb_lepton)  
  
Once connected:  

  1. **adb install YourPackage.apk**  

  2. Click on your application in the Android interface displayed in headset.


##  Notes
  * **Multiple adb versions** - If you get the error message:   

Unable to reconnect device. error: protocol fault (couldn't read status length): connection reset
That probably means you have something else trying to use adb. Make sure things like Android Studio are closed.


