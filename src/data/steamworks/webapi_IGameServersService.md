---
source: https://partner.steamgames.com/doc/webapi/IGameServersService
timestamp: 2026-12-08
title: webapi_IGameServersService.md
---

IGameServersService Interface
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steamworks Web API Reference](https://partner.steamgames.com/doc/webapi) > [IGameServersService Interface](https://partner.steamgames.com/doc/webapi/IGameServersService)
Methods to improve the administration of Steam Game Servers.  
  
**NOTE:** This is a Service interface, methods in this interface should be called with the `input_json` parameter.  
  
For more info on how to use the Steamworks Web API please see the [Web API Overview](https://partner.steamgames.com/doc/webapi_overview).
##  GetAccountList
GET https://api.steampowered.com/IGameServersService/GetAccountList/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
  
Gets a list of game server accounts with their logon tokens
##  CreateAccount
POST https://api.steampowered.com/IGameServersService/CreateAccount/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **appid**  | uint32  | ✔  | The app to use the account for  |  
| **memo**  | string  | ✔  | The memo to set on the new account  |  
  
Creates a persistent game server account
##  SetMemo
POST https://api.steampowered.com/IGameServersService/SetMemo/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **steamid**  | uint64  | ✔  | The SteamID of the game server to set the memo on  |  
| **memo**  | string  | ✔  | The memo to set on the new account  |  
  
This method changes the memo associated with the game server account. Memos do not affect the account in any way. The memo shows up in the GetAccountList response and serves only as a reminder of what the account is used for.
##  ResetLoginToken
POST https://api.steampowered.com/IGameServersService/ResetLoginToken/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **steamid**  | uint64  | ✔  | The SteamID of the game server to reset the login token of  |  
  
Generates a new login token for the specified game server
##  DeleteAccount
POST https://api.steampowered.com/IGameServersService/DeleteAccount/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **steamid**  | uint64  | ✔  | The SteamID of the game server account to delete  |  
  
Deletes a persistent game server account
##  GetAccountPublicInfo
GET https://api.steampowered.com/IGameServersService/GetAccountPublicInfo/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **steamid**  | uint64  | ✔  | The SteamID of the game server to get info on  |  
  
Gets public information about a given game server account
##  QueryLoginToken
GET https://api.steampowered.com/IGameServersService/QueryLoginToken/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **login_token**  | string  | ✔  | Login token to query  |  
  
Queries the status of the specified token, which must be owned by you
##  GetServerSteamIDsByIP
GET https://api.steampowered.com/IGameServersService/GetServerSteamIDsByIP/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **server_ips**  | string  | ✔  |   |  
  
Gets a list of server SteamIDs given a list of IPs
##  GetServerIPsBySteamID
GET https://api.steampowered.com/IGameServersService/GetServerIPsBySteamID/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **server_steamids**  | uint64  | ✔  |   |  
  
Gets a list of server IP addresses given a list of SteamIDs
