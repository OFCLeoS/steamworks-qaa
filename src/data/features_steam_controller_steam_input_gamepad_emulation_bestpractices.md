---
source: https://partner.steamgames.com/doc/features/steam_controller/steam_input_gamepad_emulation_bestpractices
timestamp: 2026-12-08
title: features_steam_controller_steam_input_gamepad_emulation_bestpractices.md
---

Steam Input Gamepad Emulation - Best Practices
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Steam Input](https://partner.steamgames.com/doc/features/steam_controller) > [Steam Input Gamepad Emulation - Best Practices](https://partner.steamgames.com/doc/features/steam_controller/steam_input_gamepad_emulation_bestpractices)
Steam Input is a service allowing Steam users to play any controller-supported game with the device of their choice. Steam Input will translate the user's input into something the game understands through either Gamepad Emulation, Mouse and Keyboard Emulation, or Steam Input API. Here we will focus on how to best use Steam Input Gamepad Emulation to extend your game's existing controller support.  
  
What's Gamepad Emulation?  

  * On Windows the Steam Overlay will hook traditional gamepad input APIs such as XInput, DirectInput, RawInput, and Windows.Gaming.Input and inject an emulated Xbox controller device. On macOS and Linux emulated controller input is provided by a driver.  

  * The controller will show up in your game as an Xbox controller which means that controllers with extra inputs will have some of them duplicated, ex: PlayStation trackpad click and the options button both mapping to XInput's Start button.  

  * In addition to normal gamepad input it's possible to bind Switch, PlayStation, and Steam Controller gyro inputs to mouse emulation and provide motion controls. This only works in games with a single local player because there is only one mouse input and also relies on the game accepting simultaneous mouse and gamepad input. If you're interested in these features without those caveats please consider adding [Steam Input API](https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_devs)  

  * You can query the type of controller currently from Steam in order to show device specific glyphs but you are limited to the types supported by your current Steamworks SDK. If you're interested in future-proof glyph support please integrate [Steam Input API](https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_devs)  

  * You may have users playing via Steam Input even for controllers you already support because Steam Remote Play uses it to provide input while streaming and a sizable portion of users have also enabled Steam Input for reconfiguring their controllers across the Steam library. Overall roughly a quarter of all controller sessions on Steam in 2020 used Steam Input, including nearly half of all PlayStation controller sessions.

  
Over 2000 games on Steam use Gamepad Emulation for at least one controller type, including notable games such as Monster Hunter: World, Ace Combat 7, Dragon Quest XI, Into the Breach, and Middle Earth: Shadow of War though not all of them are following the full list of best practices. Here we'll highlight Into the Breach because they are doing a great job of following each of these best practices.
##  Showing device specific art
We support a few ways to get device specific glyphs with Steam Input Gamepad Emulation – one for games that can load images at run-time that is future-proofed (meaning that when Steam updates Steam Input it will work without any game updates) and two for games which need to bake the images into their assets or want to use the same stylized art from the console ports of their game. Into the Breach uses their own art for Xbox/Steam Controllers:  
  
![intothebreach_xbox.PNG](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/intothebreach_xbox.PNG)  
  
PlayStation:  
  
![intothebreach_ps4.PNG](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/intothebreach_ps4.PNG)  
  
and Nintendo Switch controllers:  
  
![intothebreach_switchpro.PNG](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/intothebreach_switchpro.PNG)
Note: Even when using your own art we suggest you fallback to Steam's art when you don't recognize a controller or call our helper function to find the closest option that existed when your game was released so when future devices are added they have reasonable glyphs.
##  Showing Steam's Future-Proofed Glyphs
You'll need to make use of the following functions:  

  * [ISteamInput::GetControllerForGamepadIndex](https://partner.steamgames.com/doc/api/ISteamInput#GetControllerForGamepadIndex)  

  * [ISteamInput::GetAnalogActionOriginFromXboxOrigin](https://partner.steamgames.com/doc/api/ISteamInput#GetActionOriginFromXboxOrigin)  

  * [ISteamInput::GetGlyphForActionOrigin](https://partner.steamgames.com/doc/api/isteaminput#GetGlyphForActionOrigin)

  
Example code:  
  

// Initialize the interface before using individual functions - this only needs to be called once! SteamInput()->Init() // ... // SteamAPI_RunCallbacks() will call the RunFrame functions for any initialized interfaces and most // games will already be calling this periodically. If you aren't doing that you'll need to manually update // the Steam Input interface SteamInput()->RunFrame(); // ... // Replace with the XInputslot you are querying for. This number is between 0 and 3 // If you're using RawInput for device detection before deciding which API to use, please // see the "Using RawInput For Device Detection" section. int nXinputSlot = 0; // Replace with the button you are querying for EXboxOrigin eXboxButtonToGetGlyphFor = k_EXboxOrigin_A; EInputActionOrigin buttonOrigin = k_EInputActionOrigin_XBoxOne_A; // If the controller is configured through Steam Input - translate the button InputHandle_t controller1Handle = SteamInput()->GetControllerForGamepadIndex( nXinputSlot ); if ( controller1Handle > 0 ) { // Valid handles are non-zero, this is a controller configured through Steam Input // Note: controllers that are using Steam Input API will not return a handle through GetControllerForGamepadIndex() buttonOrigin = SteamInput()->GetActionOriginFromXboxOrigin( controller1Handle, k_EXboxOrigin_A ); } else { // Valid handles are non-zero, this is a normal Xbox controller // Continue using the original button } // The EInputActionOrigin values will continue to grow as Steam adds support, but that is OK because // in this example we will get the device images from Steam which can also provide a new glyph image // Get the image from the Steam client const char *localGlyphPath = SteamInput()->GetGlyphForActionOrigin( buttonOrigin ); printf( "path = %s\n", localGlyphPath ); // "path = C:\Program Files (x86)\Steam\tenfoot\resource\images\library\controller\api\ps4_button_x.png" // Replace this with a function from the game that turns a file path into a usable game texture glyphTextureID = loadButtonGlyphTextureFromLocalPath( localGlyphPath ); 
##  Showing Your Own Art - Glyph Palette
If you are using multiple glyph palettes and choose which one to use based on controller type, you can ask Steam for this info by XInput slot using:  

  * [ISteamInput::GetControllerForGamepadIndex](https://partner.steamgames.com/doc/api/ISteamInput#GetControllerForGamepadIndex)  

  * [ISteamInput::GetInputTypeForHandle](https://partner.steamgames.com/doc/api/ISteamInput#GetInputTypeForHandle)

  
Example code:  

// Initialize the interface before using individual functions - this only needs to be called once! SteamInput()->Init() // ... // SteamAPI_RunCallbacks() will call the RunFrame functions for any initialized interfaces and most // games will already be calling this periodically. If you aren't doing that you'll need to manually update // the Steam Input interface SteamInput()->RunFrame(); // ... // Replace with the XInput slot you are querying for. This number is between 0 and 3 // If you're using RawInput for device detection before deciding which API to use, please // see the "Using RawInput For Device Detection" section. int nXinputSlotIndex = 0; InputHandle_t inputHandle = SteamInput()->GetControllerForGamepadIndex( nXinputSlotIndex ); if ( inputHandle == 0 ) { // Valid Input handles are non-zero, this is a normal Xbox controller.  } else { // Steam will always return an enum value that was valid for your SDK version. ESteamInputType inputType = SteamInput()->GetInputTypeForHandle( inputHandle ); switch( inputType ) { case k_ESteamInputType_Unknown: printf( "unknown!\n" ); break; case k_ESteamInputType_SteamController: printf( "Steam controller!\n" ); break; case k_ESteamInputType_XBox360Controller: printf( "XBox 360 controller!\n" ); break; case k_ESteamInputType_XBoxOneController: printf( "XBox One controller!\n" ); break; case k_ESteamInputType_GenericXInput: printf( "Generic XInput!\n" ); break; case k_ESteamInputType_PS4Controller: printf( "PS4 controller!\n" ); break; } } 
##  Showing Your Own Art - Per Button Art
If you're using a single look up table indexed by action origins you can use these functions to implement device specific glyphs and translate any unrecognized controllers to their closest equivalents.  

  * [ISteamInput::GetControllerForGamepadIndex](https://partner.steamgames.com/doc/api/ISteamInput#GetControllerForGamepadIndex)  

  * [ISteamInput::GetAnalogActionOriginFromXboxOrigin](https://partner.steamgames.com/doc/api/ISteamInput#GetActionOriginFromXboxOrigin)  

  * [ISteamInput::TranslateActionOrigin](https://partner.steamgames.com/doc/api/ISteamInput#TranslateActionOrigin)

  
Example code:  

// Initialize the interface before using individual functions - this only needs to be called once! SteamInput()->Init() // ... // SteamAPI_RunCallbacks() will call the RunFrame functions for any initialized interfaces and most // games will already be calling this periodically. If you aren't doing that you'll need to manually update // the Steam Input interface SteamInput()->RunFrame(); // ... // Replace with the XInput slot you are querying for. This number is between 0 and 3 // If you're using RawInput for device detection before deciding which API to use, please // see the "Using RawInput For Device Detection" section. int nXinputSlot = 0; // Replace with the button you are querying for EXboxOrigin eXboxButtonToGetGlyphFor = k_EXboxOrigin_A; EInputActionOrigin buttonOrigin = k_EInputActionOrigin_XBoxOne_A; // If the controller is configured through Steam Input - translate the button InputHandle_t controller1Handle = SteamInput()->GetControllerForGamepadIndex( nXinputSlot ); if ( controller1Handle > 0 ) { // Valid handles are non-zero, this is a controller configured through Steam Input // Note: controllers that are using Steam Input API will not return a handle through GetControllerForGamepadIndex() buttonOrigin = SteamInput()->GetActionOriginFromXboxOrigin( controller1Handle, k_EXboxOrigin_A ); //i.e, k_EInputActionOrigin_PS4_X } else { // Valid handles are non-zero, this is a normal Xbox controller // Continue using the original button } // Steam will continue to add action origins and future controllers will exceed the current range // If you want to test you could fake that Switch/PS5 controllers don't exist and change this to: // if ( buttonOrigin >= k_EInputActionOrigin_XBox360_Reserved10 ) if ( buttonOrigin >= k_EInputActionOrigin_Count ) { // We didn't ship any art in our game for this origin! I guess Steam has added support for // a new controller. Let's get the closest value that was supported by the SDK we built against buttonOrigin = SteamInput()->TranslateActionOrigin( k_ESteamInputType_Unknown, buttonOrigin ); } // Replace this with a function from the game that returns your art for a button int glyphTextureID = getHardCodedButtonGlyphTexture( buttonOrigin ); 
##  Using RawInput For Device Detection
Some games will use RawInput to support more than 4 controllers or will use it to determine if they have PlayStation controllers connected. This API will also return other non-gamepad devices and doesn't have a reliable index to directly map from Steam Input functions. Instead you can get this info by querying RIDI_DEVICENAME string from GetRawInputDeviceInfo() which is encoded with the USB VID/PID of real device, gamepad index, and Steam Input handle with the following format:  
\\\\.\pipe\HID#VID_045E&PID_028E&IG_00#{Real device VID}&{Real Device PID}&{Steam Input API handle}#{Steam Input Gamepad Index}#{ProcessID}  
For example, \\\\.\pipe\HID#VID_045E&PID_028E&IG_00#045E&0B00&00045EB00704DAF3#0#20160 for an Xbox one controller with a VID/PID of 0x45e/0x0b00.  
  
Example code:  

#define VALVE_DIRECTINPUT_GAMEPAD_VID 0x28DE #define VALVE_DIRECTINPUT_GAMEPAD_PID 0x11FF #define STEAM_INPUT_VID_INDEX 37 #define STEAM_INPUT_PID_INDEX 42 #define STEAM_INPUT_SIAPI_HANDLE_INDEX 47 #define STEAM_INPUT_GAMEPAD_INDEX 64 #define MAX_PATH 260 //... void YourFunction() { PRAWINPUTDEVICELIST devices = NULL; UINT i, j, device_count = 0; if ((GetRawInputDeviceList(NULL, &device_count, sizeof(RAWINPUTDEVICELIST)) == -1) || (!device_count)) { return; /* oh well. */ } devices = (PRAWINPUTDEVICELIST)malloc(sizeof(RAWINPUTDEVICELIST) * device_count); if (devices == NULL) { return; } if (GetRawInputDeviceList(devices, &device_count, sizeof(RAWINPUTDEVICELIST)) == -1) { free(devices); return; /* oh well. */ } for (i = 0; i < device_count; i++) { RID_DEVICE_INFO rdi; char devName[MAX_PATH]; UINT rdiSize = sizeof(rdi); UINT nameSize = MAX_PATH; rdi.cbSize = sizeof(rdi); if ( devices[i].dwType == RIM_TYPEHID && GetRawInputDeviceInfoA( devices[i].hDevice, RIDI_DEVICEINFO, &rdi, &rdiSize ) != (UINT)-1 && GetRawInputDeviceInfoA( devices[i].hDevice, RIDI_DEVICENAME, devName, &nameSize ) != (UINT)-1 ) { if ( rdi.hid.dwVendorId == VALVE_DIRECTINPUT_GAMEPAD_VID && rdi.hid.dwProductId == VALVE_DIRECTINPUT_GAMEPAD_PID ) { uint32 ulVID = strtoul( &devName[STEAM_INPUT_VID_INDEX], NULL, 16 ); uint32 ulPID = strtoul( &devName[STEAM_INPUT_PID_INDEX], NULL, 16 ); uint64 ulDeviceHandle = strtoull( &devName[STEAM_INPUT_SIAPI_HANDLE_INDEX], NULL, 16 ); uint32 unGamepadIndex = strtoul( &devName[STEAM_INPUT_GAMEPAD_INDEX], NULL, 16 ); Log( "Raw input device: VID = 0x%x, PID = 0x%x, handle = 0x%llx, index = 0x%x, %s\n", ulVID, ulPID, ulDeviceHandle, unGamepadIndex, devName ); // You can now use either the VID/PID to identify the device directly or use ulDeviceHandle with GetInputTypeForHandle ESteamInputType inputType = SteamInput()->GetInputTypeForHandle( ulDeviceHandle ); switch( inputType ) { case k_ESteamInputType_Unknown: printf( "unknown!\n" ); break; case k_ESteamInputType_SteamController: printf( "Steam controller!\n" ); break; case k_ESteamInputType_XBox360Controller: printf( "XBox 360 controller!\n" ); break; case k_ESteamInputType_XBoxOneController: printf( "XBox One controller!\n" ); break; case k_ESteamInputType_GenericGamepad: printf( "Generic Gamepad(DirectInput)!\n" ); break; case k_ESteamInputType_PS3Controller: case k_ESteamInputType_PS4Controller: case k_ESteamInputType_PS5Controller: printf( "PlayStation controller!\n" ); break; } } else { // Device is not a controller through Steam Input - use your normal controller ID logic continue; } } } free(devices); } 
##  Setting the Steamworks Settings
The first step is to setup which controllers will use Steam Input in the Opt-in section on the Steamworks settings under Application->Steam Input. For a standard game w/ Xbox controller support we recommend checking all checkboxes other than Xbox:  
  
![steamworks_steam_input_optin_settings.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/steamworks_steam_input_optin_settings.png)  
  
If your game has flight stick or racing wheel support you'll want to uncheck the box for Generic/DirectInput controllers because Steam doesn't support remapping those devices.
##  Selecting a configuration
You can choose to create your own configuration or pick from one of our premade templates. It is not necessary to create your own configuration unless you plan tweaking the configurations away from our defaults or labeling individual bindings with what they do in-game. The built-in templates for Steam Input are localized into all Steam's languages so please make sure you also localize your configuration to avoid English being shown to non-English users.
##  Picking a template
Console controllers do not differentiate between the various gamepad template variants, but these settings are important for the Steam Controller. Here's an explanation of the templates and which type of games they are intended for:  

  * **Gamepad** - This emulates an Xbox controller with the right trackpad being turned into a raw emulated joystick. Perfect for twin-stick, platformer, or sports games.  

  * **Gamepad With High Precision Camera/Aim** - This configuration is the ideal configuration for an FPS or any game using camera controls. Be careful to test that your game supports simultaneous gamepad/mouse before selecting this, including any ancillary screens such as inventory or map screens.  

  * **Gamepad with Camera Controls** - This configuration takes mouse-style input from the trackpad and translates it into flicks of an emulated joystick. If your game can be configured to have very high joystick sensitivity, no deadzone, and a linear acceleration curve this configuration can work well, otherwise please consider using a mouse/keyboard config instead.

  
![steam_input_gamepad_templates.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/steam_input_gamepad_templates.png)  
  
Steps for setting the template live for your game in Steamworks can be found [here](https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_devs#23)
##  Creating a custom configuration
Configurations can be auto-converted between most controller types, but you'll at a minimum want to make a Steam Controller and Xbox controller configuration. 
Note: if you plan on taking advantage of device specific features like motion controls you'll want to also have one for PlayStation 4 or Nintendo Switch controllers.
##  Text Input
  
On-screen text input is not technically part of the [ISteamInput](https://partner.steamgames.com/doc/api/ISteamInput) (Steam Input), but is found instead in [ISteamUtils](https://partner.steamgames.com/doc/api/ISteamUtils). This is currently only implemented when the player launches the game through Big Picture Mode.  
  
Some quick references:  

  * [ShowGamepadTextInput](https://partner.steamgames.com/doc/api/ISteamUtils#ShowGamepadTextInput)  

  * [GetEnteredGamepadTextLength](https://partner.steamgames.com/doc/api/ISteamUtils#GetEnteredGamepadTextLength)  

  * [GetEnteredGamepadTextInput](https://partner.steamgames.com/doc/api/ISteamUtils#GetEnteredGamepadTextInput)

  
**Localizing your configuration**  
Making a localized configuration is a little bit more complicated when not using Steam Input API but it is still achievable.  

  * To start make sure you have not edited your configuration since the last time it was exported. Open the configurator and make an edit (it is ok to make, then revert a change).  

  * Go to your Steam\Logs\controller_ui.txt log and look for a string like this:  

Steam Controller Saving Controller Configuration Autosave for [CONTROLLER SERIAL NUMBER]- AppID: [YOUR APPID]. Loaded Config for Local Selection Path for App ID [YOUR APPID], Controller 0: F:\ProgramFiles\Steam\client\userdata\[STEAMID]\config\controller_configs\apps\[YOUR APPID]\[CONTROLLER SERIAL]\guest\controller_configuration.vdf
  * Insert localization tokens for the bindings you want to localize  

    * Title/Description: 
"controller_mappings" { "version" "3" "revision" "5" "title" "#title" "description" "#description" ... 
    * Button bindings:
"button_a" { "activators" { "Full_Press" { "bindings" { "binding" "xinput_button A, #abutton" } } } } ...
  * And then make corresponding values for each language in the localization block:  

"localization" { "english" { "title" "This is a localized title" "description" "This is a localized description. The button diamond binding also have localized names." "abutton" "Your name here 1" "bbutton" "Your name here 2" "xbutton" "Your name here 3" "ybutton" "Your name here 4" } ... 
  * You can now export the configuration and set it in the partner site with [these instructions](https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_devs#21). You will want to set the "use action block" checkbox for one your configurations.

  
The example configuration can be previewed in the steam client by entering this URL in your browser: steam://controllerconfig/681280/1744110334 or you can find the VDF file [here](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/ExampleLocalizedConfiguration.vdf)
