---
source: https://partner.steamgames.com/doc/api/ISteamVideo
timestamp: 2026-12-08
title: api_ISteamVideo.md
---

ISteamVideo Interface
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steamworks API Reference](https://partner.steamgames.com/doc/api) > [ISteamVideo Interface](https://partner.steamgames.com/doc/api/ISteamVideo)
Provides functions to interface with the Steam video and broadcasting platforms.  
  
See [features/streaming_video](https://partner.steamgames.com/doc/features/streaming_video) for more information.
##  Member Functions
Member functions for `ISteamVideo` are called through the global accessor function `SteamVideo()`.
##  GetOPFSettings
void GetOPFSettings( AppId_t unVideoAppID );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unVideoAppID**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  | The video app ID to get the OPF details of.  |  
  
Get the OPF details for 360 video playback  
  
To retrieve the 360 OPF (open projection format) data to playback a 360 video, start by making a call to this, then the callback will indicate whether the request was successful. If it was successful, the actual OPF JSON data can be retrieved with a call to [GetOPFStringForApp](https://partner.steamgames.com/doc/api/ISteamVideo#GetOPFStringForApp).  
  
**Returns:** void  
Triggers a [GetOPFSettingsResult_t](https://partner.steamgames.com/doc/api/ISteamVideo#GetOPFSettingsResult_t) callback.
##  GetOPFStringForApp
bool GetOPFStringForApp( AppId_t unVideoAppID, char *pchBuffer, int32 *pnBufferSize );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unVideoAppID**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  | The video app ID to get the OPF string for.  |  
| **pchBuffer**  | char *  | Returns the OPF string by writing it to this buffer.  |  
| **pnBufferSize**  |  [int32](https://partner.steamgames.com/doc/api/steam_api#int32) *  | This should be set to the size of `pchBuffer`, and returns the number of bytes written to `pchBuffer`.  |  
  
Gets the OPF string for the specified video App ID.  
  
Once the callback for [GetOPFSettingsResult_t](https://partner.steamgames.com/doc/api/ISteamVideo#GetOPFSettingsResult_t) has been raised and the EResult indicates success, then calling this will return back the actual OPF data in a JSON format. The size of the OPF string varies, but at this time 48,000 bytes should be sufficient to contain the full string. If it is not, `pnBufferSize` will be set to the size required. In that case, make a second call with the correct buffer size.  
  
**NOTE:** The data returned in a successful call to GetOPFStringForApp() can only be retrieved once. If you need to retrieve it multiple times, a call to [GetOPFSettings](https://partner.steamgames.com/doc/api/ISteamVideo#GetOPFSettings) will need to be made each time.  
  
**Returns:** bool  
**true** if we have the OPF details from a previous call to [GetOPFSettings](https://partner.steamgames.com/doc/api/ISteamVideo#GetOPFSettings), otherwise **false**.  
  
Returns the details in `pchBuffer`.  
  
For a description of the OPF format and an example response, please see the [Pixvana OPF web page](https://pixvana.com/open-projection-format/).
##  GetVideoURL
void GetVideoURL( AppId_t unVideoAppID );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unVideoAppID**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  | The video app ID to receive the video stream for.  |  
  
Asynchronously gets the URL suitable for streaming the video associated with the specified video app ID.  
  
**Returns:** void  
Triggers a [GetVideoURLResult_t](https://partner.steamgames.com/doc/api/ISteamVideo#GetVideoURLResult_t) callback.  
  
  
**See Also:** [DASH on Wikipedia](https://en.wikipedia.org/wiki/Dynamic_Adaptive_Streaming_over_HTTP)
##  IsBroadcasting
bool IsBroadcasting( int *pnNumViewers );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pnNumViewers**  | int *  | Returns the number of viewers currently watching the live broadcast.  |  
  
Checks if the user is currently live broadcasting and gets the number of users.  
  
**Returns:** bool  
**true** if user is uploading a live broadcast, otherwise **false**.  
  
Returns the number of viewers via `pnNumViewers` if the user is currently broadcasting.
##  Callbacks
These are callbacks which can be fired by calling [SteamAPI_RunCallbacks](https://partner.steamgames.com/doc/api/steam_api#SteamAPI_RunCallbacks). Many of these will be fired directly in response to the member functions of `ISteamVideo`.
##  BroadcastUploadStart_t
Automatically called whenever the user starts broadcasting.  
  
This callback has no fields.
##  BroadcastUploadStop_t
Automatically called whenever the user stops broadcasting.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EBroadcastUploadResult](https://partner.steamgames.com/doc/api/steam_api#EBroadcastUploadResult)  | The reason why the broadcast has stopped.  |  
##  GetOPFSettingsResult_t
Triggered when the OPF Details for 360 video playback are retrieved.  
After receiving this you can use [GetOPFStringForApp](https://partner.steamgames.com/doc/api/ISteamVideo#GetOPFStringForApp) to access the OPF details.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  
Possible values:  

  * [k_EResultOK](https://partner.steamgames.com/doc/api/steam_api#k_EResultOK) - Success  

  * [k_EResultInvalidParam](https://partner.steamgames.com/doc/api/steam_api#k_EResultInvalidParam) - This application is not a video and cannot be streamed.  

  * [k_EResultFileNotFound](https://partner.steamgames.com/doc/api/steam_api#k_EResultFileNotFound) - This video has not been processed for streaming.  

  * [k_EResultAccessDenied](https://partner.steamgames.com/doc/api/steam_api#k_EResultAccessDenied) - The video could not be accessed. Please ensure the account you are logged in with owns this video.  

  * [k_EResultNoConnection](https://partner.steamgames.com/doc/api/steam_api#k_EResultNoConnection) [k_EResultServiceUnavailable](https://partner.steamgames.com/doc/api/steam_api#k_EResultServiceUnavailable) - The video service is not available.  

  * [k_EResultTimeout](https://partner.steamgames.com/doc/api/steam_api#k_EResultTimeout) - This video is not currently available to stream.  

  * [k_EResultBlocked](https://partner.steamgames.com/doc/api/steam_api#k_EResultBlocked) - Sorry, this video is not yet available to watch.

 |  
| **m_unVideoAppID**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  | The app ID of the video that we got the details of.  |  
  
**Associated Functions:** [GetOPFSettings](https://partner.steamgames.com/doc/api/ISteamVideo#GetOPFSettings)
##  GetVideoURLResult_t
Provides the result of a call to [GetVideoURL](https://partner.steamgames.com/doc/api/ISteamVideo#GetVideoURL).  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  

  * [k_EResultOK](https://partner.steamgames.com/doc/api/steam_api#k_EResultOK) if the call is successful.  

  * [k_EResultInvalidParam](https://partner.steamgames.com/doc/api/steam_api#k_EResultInvalidParam) if the app ID provided is not a video app ID or if the user does not own a license for it.

 |  
| **m_unVideoAppID**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  | The App ID provided in the original call to [GetVideoURL](https://partner.steamgames.com/doc/api/ISteamVideo#GetVideoURL).  |  
| **m_rgchURL**  | char［256］  | If the call was successful this contains the URL to the [MPEG-DASH Standard](http://en.wikipedia.org/wiki/Dynamic_Adaptive_Streaming_over_HTTP) schema formatted xml document which can be used to stream the content.  |  
  
**Associated Functions:** [GetVideoURL](https://partner.steamgames.com/doc/api/ISteamVideo#GetVideoURL)
##  Constants
These are constants which are defined for use with ISteamVideo.  
  
  
| Name  | Type  | Value  | Description  |  
| --- | --- | --- | --- |  
| **STEAMVIDEO_INTERFACE_VERSION**  | const char *  | "STEAMVIDEO_INTERFACE_V002"  |   |
