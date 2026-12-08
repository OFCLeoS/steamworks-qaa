---
source: https://partner.steamgames.com/doc/features/steam_audio
timestamp: 2026-12-08
title: features_steam_audio.md
---

Steam Audio
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Steam Audio](https://partner.steamgames.com/doc/features/steam_audio)
Steam Audio is an open-source, cross-platform software toolkit for spatial audio. You can use it to add rich, immersive positional and environmental audio effects to games and VR/AR apps. Steam Audio offers a wide variety of features, including:
##  Overview
  

  * **Render 3D positional audio.** Steam Audio binaurally renders direct sound using HRTFs to accurately model the direction of a sound source relative to the listener. Users can get an impression of the height of the source, as well as whether the source is in front of or behind them.  
  

  * **Render 3D audio for Ambisonic content.** Steam Audio can also spatialize Ambisonics audio clips, rotating them based on the listener’s orientation in the virtual world. This is useful for creating spatialized ambiences that are fixed in place relative to the virtual world.  
  

  * **Use custom HRTFs using SOFA files.** In addition to its built-in HRTF, Steam Audio can spatialize point sources and Ambisonics sources using any HRTF specified by the user. These files should be in the AES standard [SOFA format](https://www.sofaconventions.org/).  
  

  * **Model occlusion of sound sources.** Steam Audio can quickly model raycast occlusion of direct sound by solid objects. Steam Audio also models partial occlusion for non-point sources, and transmission of occluded sound through the occluding geometry.  
  

  * **Model reflections and related environmental audio effects.** Steam Audio can model how sound is reflected by solid objects. This can be used to model many kinds of environmental audio effects, including slap echoes, flutter echoes, occlusion of sound by buildings, and more.  
  

  * **Model propagation of sound along multiple paths.** Steam Audio can model how sound propagates from the source to the listener, along multiple paths. This can be used to correctly spatialize sound that reaches the listener after traveling along hallways, around corners, through doors and windows, and more.  
  

  * **Create environmental audio effects tailored to your scene.** Steam Audio analyzes the size, shape, layout, and material properties of rooms and objects in your scene. It uses this information to automatically calculate occlusion, reflections, and other environmental effects by simulating the physics of sound.  
  

  * **Automate the process of authoring reverbs and other environmental audio effects.** With Steam Audio, you don’t have to manually place effect filters throughout your scene, and you don’t have to manually tweak the filters everywhere. Steam Audio uses an automated real-time or pre-computation based process where environmental audio properties are calculated (using physics principles) throughout your scene.  
  

  * **Change acoustics in real-time in response to moving geometry.** Steam Audio can model how moving geometry impacts occlusion, reflections, and other environmental effects. For example, opening doors can result in an occluded sound becoming unoccluded; making a room larger during gameplay can increase the amount of reverb in it.  
  

  * **Render high-quality convolution reverbs.** Steam Audio can calculate convolution reverb, which results in compelling environments that sound more realistic than with parametric reverb. This is particularly true for outdoor spaces, where parametric reverbs have several limitations.  
  

  * **Use multi-core CPU and GPU acceleration.** Steam Audio can use multi-core CPUs to accelerate simulation of environmental effects. Steam Audio can also use supported GPUs for accelerating simulation and rendering of environmental effects, while ensuring that its audio workloads do not adversely impact other GPU workloads or frame rate stability.  
  

  * **Balance physical realism and artistic intent.** Steam Audio lets designers modify the results of physics-based simulation before they are used for rendering audio effects. This lets designers treat the simulation results as a high-quality starting point, while providing many ways to tweak the results to achieve their artistic goals. For example, designers can adjust the material-dependent EQ filters used to model transmission of sound through geometry, or make a reverb tail longer or shorter while retaining the characteristics of the early reflections.


##  Integrations
  
Steam Audio includes the following integrations with game engines and audio middleware:  
  

  * Unity 2017.3 or later [(documentation)](https://valvesoftware.github.io/steam-audio/doc/unity/index.html)  

  * Unreal Engine 4.27 or later [(documentation)](https://valvesoftware.github.io/steam-audio/doc/unreal/index.html)  

  * FMOD Studio 2.00 or later [(documentation)](https://valvesoftware.github.io/steam-audio/doc/fmod/getting-started.html)  

  * C/C++ SDK to allow integrating Steam Audio with any other game engine or audio middleware [(documentation)](https://valvesoftware.github.io/steam-audio/doc/capi/index.html)


##  Supported Platforms
  
Steam Audio supports the following platforms:  
  

  * Windows 7 or later (32-bit and 64-bit)  

  * Linux (32-bit and 64-bit, tested with Ubuntu 18.04 LTS)  

  * macOS 10.7 or later (64-bit Intel)  

  * Android 5.0 or later (32-bit ARM, 64-bit ARM, 32-bit Intel, and 64-bit Intel)  

  * iOS 11.0 or later (64-bit ARM)

  
The C/C++ SDK and various plugins are built using the cross-platform [CMake build system](https://cmake.org/), allowing it to be ported to other platforms as needed.
##  Links
  

  * [Downloads & Documentation](https://valvesoftware.github.io/steam-audio/downloads.html)  

  * [Source Code](https://github.com/ValveSoftware/steam-audio)  

  * [Issue Tracker](https://github.com/ValveSoftware/steam-audio/issues)  

  * [Community Forum](https://steamcommunity.com/app/596420/discussions/)


