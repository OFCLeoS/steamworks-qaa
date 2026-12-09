---
source: https://partner.steamgames.com/doc/webapi/ISteamWebAPIUtil
timestamp: 2026-12-08
title: webapi_ISteamWebAPIUtil.md
---

ISteamWebAPIUtil Interface
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steamworks Web API Reference](https://partner.steamgames.com/doc/webapi) > [ISteamWebAPIUtil Interface](https://partner.steamgames.com/doc/webapi/ISteamWebAPIUtil)
Provides miscellaneous Web API related functionality through utility methods.  
  
For more info on how to use the Steamworks Web API please see the [Web API Overview](https://partner.steamgames.com/doc/webapi_overview).
##  GetServerInfo
GET https://api.steampowered.com/ISteamWebAPIUtil/GetServerInfo/v1/
  
This call has no additional parameters.
##  GetSupportedAPIList
GET https://api.steampowered.com/ISteamWebAPIUtil/GetSupportedAPIList/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  |   | The Steamworks Web API authentication key which is required to receive restricted methods.  |  
  
Gets the list of supported API calls. This is used to build this documentation.
