---
source: https://partner.steamgames.com/doc/features/steam_controller/device/ps4_controller
timestamp: 2026-12-08
title: features_steam_controller_device_ps4_controller.md
---

Sony PlayStation 4 Controller
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Steam Input](https://partner.steamgames.com/doc/features/steam_controller) > [Steam Input Devices](https://partner.steamgames.com/doc/features/steam_controller/device) > [Sony PlayStation 4 Controller](https://partner.steamgames.com/doc/features/steam_controller/device/ps4_controller)
##  Overview
  
The Sony PlayStation 4 controller* was the first third party device to get official Steam Input support. It shares certain features with the Steam controller that are lacking in the XInput standard (central trackpad & gyroscope), while hewing to a more traditional twin-stick form factor that some players prefer.  
  
*_referring here to all compatible models, including but not limited to the DUALSHOCK 4 model_  
  
![ds4_controller.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/ds4_controller.png)  
  
The PlayStation 4 controller has all the same physical features available to XInput controllers, as well as:  
  

  * A central trackpad  

  * An internal gyroscope  

  * A programmable LED light bar


##  Face buttons
**Digital**  
The PlayStation 4 controller features four standard face buttons labeled with a SQUARE, a CROSS, a TRIANGLE, and a CIRCLE.  
  
![ds4_controller_face.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/ds4_controller_face.png)
**NOTE FOR DEVELOPERS** : In the West, the "CROSS" button is typically used for "confirm" and the "CIRCLE" button for "back/cancel", but the convention in Japan is reversed. When publishing your official configurations you might consider making appropriately labeled Western and Japanese variants for the DUALSHOCK 4 Controller
##  Joysticks
**Analog, 2 axes** (+ digital "click")  
Like most other gamepads, the PlayStation 4 Controller features two analog joysticks, on the left and right side. Unlike other controllers, they are not vertically offset. Like most modern joysticks, the sticks themselves can be clicked in as additional digital buttons.  
  
![ds4_controller_joysticks.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/ds4_controller_joysticks.png)
##  SHARE and OPTIONS
**Digital**  
The SHARE and OPTIONS buttons are on either side of the central touchpad. Although the SHARE button is reserved on the PS4 console, it is not on the PC when using the Steam Input configurator. Both buttons can be freely used by games & applications.  
  
![ds4_controller_share_options.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/ds4_controller_share_options.png)
**NOTE** : SHARE and OPTIONS correspond to SELECT and START on previous PlayStation Controller models.
##  L1 and R1 (Shoulder buttons)
**Digital**  
The shoulder buttons are pretty standard.  
  
![ds4_controller_l1_r1.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/ds4_controller_l1_r1.png)
##  L2 and R2 (Shoulder triggers)
**Analog, 1 axis (each)**  
Unlike the Steam controller, the L2 and R2 analog triggers on the PlayStation 4 controller do _not_ have a distinct digital "click" at the end of the normal analog range distinguishing a "full pull" from a "soft pull". From a hardware perspective they are purely analog input devices. However, the Steam Input configurator is able to fix this; the player may set a threshold that distinguishes a "full pull" from a "soft pull."  
  
![ds4_controller_l2_r2.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/ds4_controller_l2_r2.png)
##  Dpad
**Digital**  
The PlayStation 4 controller features a fairly standard digital pad, or Dpad. Physically, this counts as four separate digital buttons, but designed in such a way that makes it impossible to press both buttons on the same axis at the same time.  
  
![ds4_controller_dpad.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/ds4_controller_dpad.png)
##  Touchpad
**Analog, 2 axes**  
  
The PlayStation 4 controller features a single large rectangular (non-haptic) trackpad on the top of the device. It has a high resolution touch surface as well as a digital button underneath. The Steam Input configurator is able to treat this as either two separate touch regions (dividing it into left and right halves), or as one large unified touch surface. Any of these configurations can be used in the same way as the Steam controller's trackpads, with the exception of haptic feedback.  
  
![ds4_controller_touchpad.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/ds4_controller_touchpad.png)
##  Gyro sensor
**Analog, 3 axes**  
  
Like the Steam controller, the PlayStation 4 controller also has a built-in gyro sensor with similar functionality, and likewise has 3 axes of motion (pitch, yaw, and roll).  
  
![ds4_controller_gyro.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/ds4_controller_gyro.png)  

