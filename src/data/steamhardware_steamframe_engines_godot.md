---
source: https://partner.steamgames.com/doc/steamhardware/steamframe/engines/godot
timestamp: 2026-12-08
title: steamhardware_steamframe_engines_godot.md
---

Godot
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steam Hardware](https://partner.steamgames.com/doc/steamhardware) > [Steam Frame](https://partner.steamgames.com/doc/steamhardware/steamframe) > [OpenXR Game Engine Integrations](https://partner.steamgames.com/doc/steamhardware/steamframe/engines) > [Godot](https://partner.steamgames.com/doc/steamhardware/steamframe/engines/godot)
The default engine with the built-in OpenXR integration is capable of producing both Android and Linux Arm64 builds for Steam Frame.  
  
First, make sure you have turned on Developer Mode as described in the [steamframe/setup](https://partner.steamgames.com/doc/steamframe/setup) this will let you deploy to the headset.
If you’d like to use the **Steam Frame Controller Interaction Profile** you’ll need to be on at least **Godot 4.6 beta 1.**
##  Project Setup
  * **Enable OpenXR** - (Project / Project settings / XR / OpenXR) and enable stereo shaders (Project / Project settings / XR / Shaders)  

  * **OpenXR Vendors Plugin** - Optionally install the [Godot OpenXR vendors plugin](https://godotengine.org/asset-library/asset/3768) from the AssetLib tab. This will enable features such as foveated rendering.  
_Note: If you are using Godot 4.5 this plugin is required._  

  * **OpenXR Action Map** - You can optionally add the Steam Frame Controller profile but things will work via the Oculus Touch interaction profile as well.  

  * **XR Nodes** - Setup XROrigin3D and XRCamera3D nodes in your scene.  

  * **Enable XR** - Enable XR via "use_xr = true" in your viewport _(see[this documentation](https://docs.godotengine.org/en/stable/tutorials/xr/a_better_xr_start_script.html) for a more detailed version)_  

//Add this to your XROrigin3D node extends XROrigin3D func _ready() -> void: var xr_interface = XRServer.find_interface(“OpenXR”) if xr_interface and xr_interface.is_initialized(): get_viewport().use_xr = true
  

  * **Export Template** - Setup an Export Template if you haven't already (Project / Export)
##  Android:
    * **Add an Android Export Profile** _(Use the Add… button)_  

    * **Rename the profile** to Steam Frame  

    * **Enable Gradle Build** - Tick the “use gradle build” tickbox  

    * **Set XR mode** - Set the “XR Features/XR mode” to OpenXR  

    * **Enable Khronos plugin** - If you’re using the vendor plugin, tick the "Enable Khronos plugin" tickbox  

    * **Android Build Template** - Install the android build template (Project / Install Android Build Template). If you’re using a stable release, you will be prompted to install the templates. If you’re using a custom build, use the select file option to select the android template zip file.  
  
For more info: <https://docs.godotengine.org/en/stable/tutorials/xr/deploying_to_android.html>
##  Linux Arm64:
    * **Add a Linux Export Profile** (Use the Add... button)  

    * **Rename the profile** to Steam Frame Arm64  

    * **Set the Architecture** to arm64


##  Eye Tracking
Steam Frame supports Eye Tracking in Godot using the Eye Gaze Interaction extension. You can enable it in **Project Settings > OpenXR > Extensions**.
##  Foveated Rendering
Steam Frame supports the Foveated Rendering functionality in Godot via the [OpenXR Vendors Plugin](https://godotvr.github.io/godot_openxr_vendors/) (or releases [here](https://github.com/GodotVR/godot_openxr_vendors/releases)).
Version 4.2.x is needed for vendor extension support including foveated rendering. 4.2.3 is the minimum version with Linux Arm64 support. 5.x or newer recommended.
##  Steamworks
[GodotSteam 4.17](https://codeberg.org/godotsteam/godotsteam/releases) and later have the Android ARM64 and Linux ARM64 libraries and should work with Steam Frame.
##  Building to Steam Frame
For both Android and Linux builds you can use the **Export Project...** button from the export preset window to create a distributable version of your game and use the [Steam DevKit Tool](https://partner.steamgames.com/doc/steamframe/loadgames) to upload these to your Steam Frame.  
  
Alternatively, for Android builds you can deploy and test directly from the Godot IDE using **adb**. Refer to this article to get started: [steamframe/adb_lepton](https://partner.steamgames.com/doc/steamframe/adb_lepton)  
  
Once connected:  

  1. Setup your export config. If you have multiple export presets setup, make sure the one for Steam Frame is set to **runnable**.  

  2. Optionally, turn on debug capabilities (Debug / Deploy With Remote Debug).  

  3. Click on **Remote Deploy** in the top right toolbar and select **Steam Frame Lepton** from the dropdown.  
  
![steamframe-godot.webp](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/steamframe-godot.webp)


##  Official Documentation
For the most up to date information, please refer to the [official documentation](https://docs.godotengine.org/en/stable/tutorials/xr/index.html), and also be sure to check out the [Godot XR Tools](http://Godot%20XR%20Tools).
##  Notes
  * **Multiple adb versions** - If you get the error message:   

Unable to reconnect device. error: protocol fault (couldn't read status length): connection reset
That probably means you have something else trying to use adb. Make sure things like Android Studio are closed.


