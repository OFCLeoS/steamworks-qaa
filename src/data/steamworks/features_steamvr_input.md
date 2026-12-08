---
source: https://partner.steamgames.com/doc/features/steamvr/input
timestamp: 2026-12-08
title: features_steamvr_input.md
---

SteamVR Input
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Virtual Reality](https://partner.steamgames.com/doc/features/steamvr) > [SteamVR Input](https://partner.steamgames.com/doc/features/steamvr/input)
##  Overview
SteamVR Input is an API that makes it easy to support a variety of controllers and input devices in your VR application, without needing to think about supporting each controller separately.  
  
For device makers, SteamVR Input enables you to support many SteamVR applications without needing developers to build support for your device.  
  
You can read more about SteamVR Input [here.](https://steamcommunity.com/games/250820/announcements/detail/3809361199426010680)  
  
SteamVR Input is provided as part of the OpenVR SDK. You can read more here: <https://github.com/ValveSoftware/openvr/wiki/SteamVR-Input>  
  
If your application does not support SteamVR Input natively, you can still create bindings for it and share those with the community. For more information, see our guide:  
[ ![](https://images.steamusercontent.com/ugc/949590558697765272/7A5E05C87C77D6B8D9F5FD89F603190149150168/?imw=88&imh=88&ima=fit&impolicy=Letterbox&imcolor=%23000000&letterbox=true) Rebinding "Legacy" games for new controllers  A Guide for SteamVR By: Programmer Joe This is a step-by-step guide on how to rebind a "legacy" game to a new controller using the SteamVR Input system. It will go through three games as examples of this process.  ](https://steamcommunity.com/sharedfiles/filedetails/?id=1545634111)  
  
You can read about building using the SteamVR Input System and the SteamVR Unity Plugin here:  
[ ![](https://images.steamusercontent.com/ugc/946201442188552100/2E5525F7E864E1A3B65E3EFA6F90D80F11F33863/?imw=88&imh=88&ima=fit&impolicy=Letterbox&imcolor=%23000000&letterbox=true) The new SteamVR Input System and Unity  A Guide for SteamVR Knuckles Driver By: Keith Get started with Knuckles EV3, Unity, the new SteamVR Plugin for Unity, and the SteamVR Input System. This guide will walk you through starting a new project, adding actions, binding them, and making a build.  ](https://steamcommunity.com/sharedfiles/filedetails/?id=1416820276)
##  Skeletal Input
The Skeletal Input system will allow controller makers to capture the pose of the user’s hand as accurately as their sensors are able, and provide it as a stream of animation data to the running app. App developers can then use this stream to animate the hands of the user’s avatar on its own or in combination with their own animations.   
  
You can read more about Skeletal Input [here](https://steamcommunity.com/games/250820/announcements/detail/1690421280625220068)
