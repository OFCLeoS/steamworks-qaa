---
source: https://partner.steamgames.com/doc/features/steam_controller/input_source
timestamp: 2026-12-08
title: features_steam_controller_input_source.md
---

Input Sources
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Steam Input](https://partner.steamgames.com/doc/features/steam_controller) > [Input Sources](https://partner.steamgames.com/doc/features/steam_controller/input_source)
An "input source" is a region of the controller that can be thought of as a larger modular unit. This refers to a _physical_ region of the controller rather than a virtual or abstract input mode.  
  
This section provides a detailed breakdown of the different kinds of input sources known to the configurator, see [Input Sources](https://partner.steamgames.com/doc/features/steam_controller/concepts#input_sources) in the "General Concepts" page for a high-level overview.
##  Trackpad
  
![input_trackpad.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/input_trackpad.png)  
  
Trackpads are available on the Steam Controller and the PlayStation 4 Controller. The Steam Controller has left and right circular trackpads, whereas the PlayStation 4 controller features a single rectangular trackpad in the center. The Steam Input configurator can treat the PlayStation 4 controller's trackpad as one single trackpad ("Center Trackpad") or split it into two ("Left Trackpad" and "Right Trackpad"). The Steam Controller's trackpads feature haptic feedback whereas the PlayStation 4 controllers do not.  
  
Variations:  

  * Left Trackpad  

  * Right Trackpad  

  * Center Trackpad

  
Sub-inputs:  

  * The touch surface itself (analog)  

  * Clicking the surface (digital)


##  Joystick
  
![input_joystick_1.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/input_joystick_1.png)  
  
Joysticks are available on virtually all modern controllers. The PlayStation 4 and Xbox controllers all feature twin sticks, but the Steam Controller only has one, which is considered the "Left Joystick" in this case. The PlayStation 4, Xbox, and Steam controllers all feature "clickable sticks", that is, an extra digital button that sits underneath the joystick assembly itself.  
  
Variations:  

  * Left Joystick  

  * Right Joystick

  
Sub-inputs:  

  * The joystick itself (analog)  

  * Clicking the stick in (digital)


##  Button Pad
  
![input_bpad.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/input_bpad.png)  
  
The button pad is simply a collection of four digital "face buttons" arranged together in a group, usually in a diamond pattern. In the Xinput standard, these are A, B, X, and Y. On PlayStation, these are Square, Triangle, Cross, and Circle. The labels of these buttons are perhaps the single most inconsistent feature across controller designs.  
  
Any or all of the buttons can be pressed independently, but given that they are typically operated with a single thumb, the usual expectation is that no more than two buttons will be pressed together at any given time. Most typically, such button pairs are aligned on the same diagonal axis (X and A, Y and B).  
  
Sub-inputs:  

  * "South" button (e.g. A)  

  * "East" button (e.g. B)  

  * "West" button (e.g. X)  

  * "North" button (e.g. Y)


##  DPAD
  
![input_dpad.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/input_dpad.png)  
  
The Dpad, or digital pad, is a single physical input that houses four discrete digital inputs corresponding to the four cardinal directions. Unlike the button pad, the digital pad is physically constructed in such a way that only one directional input may be pressed for any given axis (it is impossible to press North and South simultaneously, but North and West is okay).  
  
Sub-inputs:  

  * South  

  * East  

  * West  

  * North


##  Trigger
  
![input_trigger.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/input_trigger.png)  
  
An analog trigger is a single-axis input typically located on the back of the controller, and sensitive to various degrees of pulling. All four major controller models feature exactly two analog triggers.  
  
Variations:  

  * Left Trigger  

  * Right Trigger

  
Sub-inputs:  

  * Analog pull  

  * Digital click*

  
_*Of the four major supported controller models, only the Steam Controller supports a discrete digital "click" at the end of a full pull. However, the player can set a threshold in the Steam Input Configurator to emulate this behavior for all other controller models._
##  Gyro
  
![input_gyro.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/input_gyro.png)  
  
The Steam Controller, PlayStation 4 controller and the recently added PS5 (DualSense) feature internal gyroscopes which allow for motion controls, aim assist, etc. The Xbox controllers have no gyro support.
##  Switch
  
The "Switch" input source is a catch-all for all the physical inputs that don't belong to another group. All of its sub-inputs are simple digital buttons.  
  
Sub-inputs:  

  * Back button  

  * Start button  

  * Left Shoulder button  

  * Right Shoulder button  

  * Left Grip paddle  

  * Right Grip paddle


##  Further reading
  

  * [Input Source Modes](https://partner.steamgames.com/doc/features/steam_controller/input_source_modes)  

  * [ISteamInput::EControllerSource](https://partner.steamgames.com/doc/api/ISteamInput#EControllerSource).


