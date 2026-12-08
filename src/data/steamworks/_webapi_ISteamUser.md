---
source: https://partner.steamgames.com/doc//webapi/ISteamUser
timestamp: 2026-12-08
title: _webapi_ISteamUser.md
---

ISteamUser Interface
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steamworks Web API Reference](https://partner.steamgames.com/doc/webapi) > [ISteamUser Interface](https://partner.steamgames.com/doc/webapi/ISteamUser)
Used to access information and interact with users.  
  
See [IPlayerService](https://partner.steamgames.com/doc/webapi/IPlayerService) for additional methods.  
  
For more info on how to use the Steamworks Web API please see the [Web API Overview](https://partner.steamgames.com/doc/webapi_overview).
##  CheckAppOwnership
GET https://partner.steam-api.com/ISteamUser/CheckAppOwnership/v4/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API publisher authentication key.  |  
| **steamid**  | uint64  | ✔  | SteamID of user  |  
| **appid**  | uint32  | ✔  | AppID to check for ownership  |  
  
Checks if the specified user owns the app. For checking if a user has a valid license, you should only need to check if the ownsapp field is true. The other fields are for cases where only the purchaser of a game should be granted something, such as a grant of in-game currency.  
  
The JSON response will contain the following fields:  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **ownsapp**  | bool  | Indicates if the user has an active license for this app.  |  
| **permanent**  | bool  | Whether the user permanently owns your app. Not true for ownership via Family Sharing, free weekends or PC Café program  |  
| **timestamp**  | string  | Time that the app was acquired.  |  
| **timeexpires**  | string  | Time that the app license will expire. Permanent licenses are marked as "never"  |  
| **ownersteamid**  | uint64  | Indicates the true owner if user is accessing this app via Family Sharing. Otherwise will be the same steamID passed in.  |  
| **sitelicense**  | bool  | Indicates if user is accessing this app through the PC Cafe program.  |  
| **usercanceled**  | bool  | Indicates if user self-canceled their license for this app.  |  
  
This method has previous versions which are no longer officially supported. They will continue to be usable but it's highly recommended that you use the latest version.  
Change history:  

  * **Version 2** - Adds element **sitelicense** to the response.  

  * **Version 3** - Adds element **usercanceled** to the response.  

  * **Version 4** - Adds element **timeexpires** to the response.

  
**NOTE:** This call requires the publisher API key that owns the specified App ID to use this method. As such this API **MUST** be called from a secure server, and can never be used directly by clients!
##  GetAppPriceInfo
GET https://partner.steam-api.com/ISteamUser/GetAppPriceInfo/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API publisher authentication key.  |  
| **steamid**  | uint64  | ✔  | SteamID of user  |  
| **appids**  | string  | ✔  | Comma-delimited list of appids (max: 100)  |  
  
**NOTE:** This call requires a publisher API key to use this method. As such this API **MUST** be called from a secure server, and can never be used directly by clients!  
  
**Example Response:**  

{ "price_info": { "220": { "packageid": 36, "currency": "USD", "initial_price": 999, "final_price": 999, "discount_percent": 0 } } } 
##  GetDeletedSteamIDs
GET https://partner.steam-api.com/ISteamUser/GetDeletedSteamIDs/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API publisher authentication key.  |  
| **rowversion**  | uint64  | ✔  | An unsigned 64-bit value used to page through deleted accounts. Pass 0 when calling this API for the first time, then pass the value returned from the previous call for each additional request. This value will need to be stored on your server for future calls.  |  
  
You can use GetDeletedSteamIDs to retrieve a list of deleted accounts that owned your game(s) before deletion. This API was created to allow for the deletion of user related data for GDPR and other personal information related purposes.  
  
The provided Steamworks Publisher Key is used for both authentication and to generate the list of appids to check against.
##  GetFriendList
GET https://partner.steam-api.com/ISteamUser/GetFriendList/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **steamid**  | uint64  | ✔  | SteamID of user  |  
| **relationship**  | string  |   | relationship type (ex: friend)  |  
  
If a user's friend list is marked as private, then GetFriendList will return an HTTP 401 Unauthorized.
##  GetPlayerBans
GET https://partner.steam-api.com/ISteamUser/GetPlayerBans/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **steamids**  | string  | ✔  | Comma-delimited list of SteamIDs  |  
  
The response from the call will look something like this:  
  

{ "players": [ { "SteamId": "77561198355051011", "CommunityBanned": false, "VACBanned": false, "NumberOfVACBans": 0, "DaysSinceLastBan": 0, "NumberOfGameBans": 0, "EconomyBan": "none" }, { "SteamId": "77561197978236369", "CommunityBanned": false, "VACBanned": true, "NumberOfVACBans": 1, "DaysSinceLastBan": 0, "NumberOfGameBans": 1, "bans": [ { "AppIdMin": 60, "AppIdMax": 60, "BanStartTime": 1780525984, "BanType": 2, "BanProviderId": 0 } ], "EconomyBan": "none" } ] } 
##  GetPlayerSummaries
GET https://partner.steam-api.com/ISteamUser/GetPlayerSummaries/v2/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **steamids**  | string  | ✔  | Comma-delimited list of SteamIDs (max: 100)  |  
  
**NOTE:** This call should only be used if your website needs to display information about a user. If your game client needs any of this information, please use the client APIs instead.  
  
This method has previous versions which are no longer officially supported. They will continue to be usable but it's highly recommended that you use the latest version.  
Change history:  

  * **Version 2** - Removes element names from arrays

  
The response from the call will look something like this:  
  

"response":{ "players":[ { "steamid":"77561198355051011", "communityvisibilitystate":1, "profilestate":1, "personaname":"Mister Manager", "lastlogoff":1556305001, "profileurl":"https://steamcommunity.com/profiles/77561198355051011/", "avatar":"https://steamcdn-a.akamaihd.net/steamcommunity/public/images/avatars/32/32f70a383a437d03af91d2f01a0776adf75201b5.jpg", "avatarmedium":"https://steamcdn-a.akamaihd.net/steamcommunity/public/images/avatars/32/32f70a383a437d03af91d2f01a0776adf75201b5_medium.jpg", "avatarfull":"https://steamcdn-a.akamaihd.net/steamcommunity/public/images/avatars/32/32f70a383a437d03af91d2f01a0776adf75201b5_full.jpg", }, { "steamid":"77561197978236369", "communityvisibilitystate":3, "profilestate":1, "personaname":"Olive The Dog", "lastlogoff":1556239336, "profileurl":"https://steamcommunity.com/id/olive_the_dog/", "avatar":"https://steamcdn-a.akamaihd.net/steamcommunity/public/images/avatars/41/555d2fbb879593c0565ce0489428a09c019feffa.jpg", "avatarmedium":"https://steamcdn-a.akamaihd.net/steamcommunity/public/images/avatars/41/555d2fbb879593c0565ce0489428a09c019feffa_medium.jpg", "avatarfull":"https://steamcdn-a.akamaihd.net/steamcommunity/public/images/avatars/41/555d2fbb879593c0565ce0489428a09c019feffa_full.jpg", } ] } 
##  GetPublisherAppOwnership
GET https://partner.steam-api.com/ISteamUser/GetPublisherAppOwnership/v4/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API publisher authentication key.  |  
| **steamid**  | uint64  | ✔  | SteamID of user  |  
  
  
This method has previous versions which are no longer officially supported. They will continue to be usable but it's highly recommended that you use the latest version.  
Change history:  

  * **Version 3** - Adds element sitelicense to the response  

  * **Version 4** - Adds element **usercanceled** to the response.  

  * **Version 5** - Adds element **timeexpires** to the response.

  
The response from the call will look something like this:  
  

"appownership":{ "apps":[ { "appid": 60, "ownsapp": true, "permanent": true, "timestamp": "2005-04-03T17:50:29Z", "timeexpires": "never", "ownersteamid": "76561197978236369", "sitelicense": false, "usercanceled": false }, { "appid": 220, "ownsapp": false, "permanent": false, "timestamp": "2024-09-17T22:27:02Z", "timeexpires": "never", "ownersteamid": "0", "sitelicense": false, "usercanceled": true, "timedtrial": false } ] } 
  
In the above example, the steamID 76561197978236369 has purchased appID 60. They also had purchased appID 220, but self-canceled it via the Steam Support site. The response will only contain either owned or usercanceled apps. If no apps are owned, then the response will contain an empty apps field.  
  
The JSON response will contain the following fields:  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **appid**  | uint32  | AppID associated with your WebAPI key  |  
| **ownsapp**  | bool  | Whether the user currently owns your app. Will be true for ownership via purchases, CD-keys, Family Sharing, free weekends or PC Café program  |  
| **permanent**  | bool  | Whether the user permanently owns your app. Not true for ownership via Family Sharing, free weekends, or PC Café program  |  
| **timestamp**  | string  | GMT time for when the user first accquired the appID  |  
| **timeexpires**  | string  | Time that the app license will expire. Permanent licenses are marked as "never"  |  
| **ownersteamid**  | uint64  | Indicates the true owner if user is accessing this app via Family Sharing. Otherwise will be the same steamID passed in  |  
| **sitelicense**  | bool  | Indicates if user is accessing this app through the PC Cafe program  |  
| **usercanceled**  | bool  | Indicates if user self-canceled their license for this app.  |  
  
**NOTE:** This call requires a publisher API key to use this method. As such this API **MUST** be called from a secure server, and can never be used directly by clients!
##  GetUserGroupList
GET https://partner.steam-api.com/ISteamUser/GetUserGroupList/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API publisher authentication key.  |  
| **steamid**  | uint64  | ✔  | SteamID of user  |  
##  ResolveVanityURL
GET https://partner.steam-api.com/ISteamUser/ResolveVanityURL/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **vanityurl**  | string  | ✔  | The vanity URL to get a SteamID for  |  
| **url_type**  | int32  |   | The type of vanity URL. 1 (default): Individual profile, 2: Group, 3: Official game group  |  
  

