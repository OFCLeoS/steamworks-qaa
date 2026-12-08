---
source: https://partner.steamgames.com/doc/features/html_surface
timestamp: 2026-12-08
title: features_html_surface.md
---

Steam HTML Surface
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Steam HTML Surface](https://partner.steamgames.com/doc/features/html_surface)
##  Overview
The Steam HTML Surface API enables the display and render of HTML-based pages directly in a game or application. It is built upon the Chromium Embedded Framework and supports HTML5 markup.
##  Getting Started with ISteamHTMLSurface
The [ISteamHTMLSurface](https://partner.steamgames.com/doc/api/ISteamHTMLSurface) interface is implemented in `isteamhtmlsurface.h` and can be found in the `public/steam` folder in the [Steamworks SDK](https://partner.steamgames.com/doc/sdk). The interface can be accessed through the `SteamHTMLSurface()` interface pointer.  
Below is a list of the most commonly used methods in this API. Please refer to the API reference for details on interacting with the web page (scrolling, clicking links), using javascript, file dialogs, etc.  

  * [ISteamHTMLSurface::Init](https://partner.steamgames.com/doc/api/ISteamHTMLSurface#Init)  
Please ensure Init is called before any use of this interface.  

  * [ISteamHTMLSurface::Shutdown](https://partner.steamgames.com/doc/api/ISteamHTMLSurface#Shutdown)  
Please ensure Shutdown is called when no longer using this interface.  

  * [ISteamHTMLSurface::CreateBrowser](https://partner.steamgames.com/doc/api/ISteamHTMLSurface#CreateBrowser)  
This function will create a browser object for display of an HTML page and return a [ISteamHTMLSurface::HTML_BrowserReady_t](https://partner.steamgames.com/doc/api/ISteamHTMLSurface#HTML_BrowserReady_t) handle to the created browser which can then be used in a CallResult for ::OnBrowserReady.  

  * [ISteamHTMLSurface::RemoveBrowser](https://partner.steamgames.com/doc/api/ISteamHTMLSurface#RemoveBrowser)  
Call this when you are done with an HTML surface. This frees the resources being used by it.  

  * [ISteamHTMLSurface::SetSize](https://partner.steamgames.com/doc/api/ISteamHTMLSurface#SetSize)  
Call this to set the size of the HTML rendering area.  

  * [ISteamHTMLSurface::LoadURL](https://partner.steamgames.com/doc/api/ISteamHTMLSurface#LoadURL)  
Navigate to the URL. Results in a [ISteamHTMLSurface::HTML_StartRequest_t](https://partner.steamgames.com/doc/api/ISteamHTMLSurface#HTML_StartRequest_t) as the request commences.  

  * [ISteamHTMLSurface::AllowStartRequest](https://partner.steamgames.com/doc/api/ISteamHTMLSurface#AllowStartRequest)  
You must call this in response to a [ISteamHTMLSurface::HTML_StartRequest_t](https://partner.steamgames.com/doc/api/ISteamHTMLSurface#HTML_StartRequest_t) callback.


##  CallBack Setup
There are a series of callbacks that can be setup to determine when certain browser events occur (see `isteamhtmlsurface.h` for a complete list). The Steamworks Example demonstrates implementing and using some of these callbacks in `htmlsurface.h/.cpp`.  
To complete a simple HTML Surface implementation, a CallBack for [ISteamHTMLSurface::HTML_NeedsPaint_t](https://partner.steamgames.com/doc/api/ISteamHTMLSurface#HTML_NeedsPaint_t) must be implemented to retrieve the image data for rendering.
##  Steamworks Example Implementation
The [Steamworks API Example Application (SpaceWar)](https://partner.steamgames.com/doc/sdk/api/example) that ships with the SDK contains a basic implementation of the Steam HTML Surface API. Upon launching the sample, scroll down and select HTML Page. The Steam Community home page will then load in the game.  
You can find the integration of the Steam HTML Surface API in the `htmlsurface.h` and `htmlsurface.cpp` files.  
NOTE: Interactivity with the web page has not been implemented in the example at this time.
