---
source: https://partner.steamgames.com/doc/store/broadcast/setting_up
timestamp: 2026-12-08
title: store_broadcast_setting_up.md
---

Setting Up A Stream
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Store Presence](https://partner.steamgames.com/doc/store) > [Livestreaming](https://partner.steamgames.com/doc/store/broadcast) > [Setting Up A Stream](https://partner.steamgames.com/doc/store/broadcast/setting_up)
##  Overview
In this tutorial, we will walk you through the steps required to broadcast your game on the Steam storefront.
##  Before You Begin
Note: Games marked as "Adult-Only" cannot be streamed on the Steam store.
  * You will need a non-limited Steam account. “Non-limited” means that the Steam account you plan to stream from must have spent at least $5 USD on the Steam store. “Limited” accounts (accounts that have not spent at least $5 USD on Steam) will not be able to create an RTMP token and will not be able to stream to a store page on Steam.  

  * The account you plan to stream from must own the game it will be streaming from. You can check this by logging into the Steam client with this account and confirming you see the game in your Steam Library.  

  * The account must either have the "Broadcast Live" permission in the Steamworks partner account, or be a member of the [Store Broadcast Beta](https://steamcommunity.com/groups/storebroadcastbeta) group.


##  Setting up your Stream using RTMP
  
The steps below will help you gather the information required to stream your game from third-party broadcasting software. Streaming on Steam uses the RTMP protocol. You won’t need to know exactly how this protocol works to stream on Steam, but some familiarity with the below concepts will be helpful.  

  1. Go to <http://steamcommunity.com/broadcast/upload/>   
  

  2. Click on "Create RTMP Token" to find an upload server. Steam will automatically select an upload server that’s close to your current location based on your IP address. The computer that is streaming your game will send video to that upload server.  
  
![stream1.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/stream1.png)  
  
  

  3. Locate your RTMP token. You will need to enter this token into your streaming software.  
  
**What is an RTMP token?**  
  
An RTMP token is a unique identifier to allow you to stream on Steam. You will generate this token at <https://steamcommunity.com/broadcast/upload>, and enter it into the software you plan to use to stream your game to Steam.
_Important_ : Treat your token like a password, and Never share it, as anyone who has it can stream as you. If you believe your key is compromised, you can invalidate it and generate a new one on this page.
  
![stream2.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/stream2.png)  
  
  

  4. Enter Your Game's AppID  
  
You can see your game’s App ID by visiting your game’s App landing page in Steamworks or going to your game’s Steam store page--your appID is in the URL.  
  
Note that you should only use the appID for your “base” game--do not use the appID for DLC, Demos, Soundtracks, or other secondary application types.  
  
![stream3.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/stream3.png)  
  
  

  5. Set Your Broadcast Permissions  
  
By default, your stream is set to “Friends Only”, which means it’s only visible by you and your friends on Steam. This is a good way to test your stream before it’s publicly visible on your store page. You can check your Stream by clicking the “Your broadcast URL” under Quick Links on this page. Once you are ready for your stream to appear publicly on your store page, you can change this permission to “Public”.  
  
![stream4.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/stream4.png)


##  Setting up OBS _(Optional)_
There are several software tools available for streaming your game to Steam. OBS is a popular free and open-source option. Below are steps to get your stream set up in OBS. Steam supports any broadcast software that supports the RTMP protocol.  
  
![stream5.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/stream5.png)  

  1. Navigate to File-->Settings-->Stream  
  

  2. In the dropdown menu, select “Custom...”  
  
![stream6.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/stream6.png)  
  

  3. In the “Server” field, use the RTMP URL generated under the “Upload Server” field at <http://steamcommunity.com/broadcast/upload/>  
  

  4. In the “Stream Key” field, enter the token provided at <http://steamcommunity.com/broadcast/upload/>  
  

  5. In OBS, navigate to File-->Settings-->Output  
  
![stream7.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/stream7.png)  
  

  6. Under Output Mode, select “Advanced” in the drop-down menu.  
  

  7. On the Streaming tab, enter Keyframe Interval to 2. _Note: This step is important. Without this setting your stream will fail to start._.   
  
If you're stream is interrupted frequently then check your [broadcast history](https://steamcommunity.com/broadcast/history) to see if you are hitting an error like the following: "Make sure your upload key-frame interval is set to 2 seconds and use constant bitrate (CBR). Limit your encoders group of picture (GOP) to at most two times your framerate." as that is the case where your keyframe interval isn't setup correctly.


##  Testing Your Stream
Once you are ready, begin streaming your game using OBS. Next, go back to <http://steamcommunity.com/broadcast/upload/> and look for a link to the right of the page called “Your Broadcast URL”.  
  
![stream8.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/stream8.png)  
  
You should see your gameplay being streamed on this page. At this point, if you set your broadcast permission to “Friends only”, your stream is not public yet.
##  Create a Steam Event For Your Game
It's a good idea to let your community know about your stream. You can do this using the Event tools on Steamworks. Below is a brief guide to setting up a Live-Stream/Broadcast event. You can learn more about Events on Steam here: <https://partner.steamgames.com/doc/marketing/event_tools>.  
  
Follow these steps:  

  1. From your game’s App Landing Page, under the section "Community & Moderation", click on “Post/Manage Events & Announcements”.  
  

  2. Click on the blue "Create new Event or Announcement" button.  
  

  3. Select “Live-Stream/Broadcast”   
  
![stream10.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/stream10.png)  
  
  

  4. Navigate to the “Broadcasting” tab  
  
![stream11.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/stream11.png)  
  
  

  5. Enable the broadcast feature on the event to reveal a few setup options for the broadcast.  
  
![stream14.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/stream14.png)  
  
Here you can enter a title for your broadcast from the list, or enter your own. If you enter a custom name, don’t forget to add localized titles.  
  
![stream12.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/stream12.png)  
  
This is where you will designate one or more Steam accounts as allowed to stream to your store page during the event. Add the account you intend to Stream with:  
  
![stream13.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/stream13.png)  
  
_Important:_ The Steam account setting up the stream and the account that is streaming must be friends in order for it to be visible on this page.  
  
**Suggested but optional:** upload artwork (which you can re-use in the future) for your livestream. This artwork will appear on both sides of your livestream.   
  
Click the “Save” button to save your event.  
  

  6. Go to the “Options” tab and confirm the start and stop times of the event are correct. You can continue your stream for up to 24 hours past the end time of your event.  
  

  7. Save and publish your event. When you start streaming during the event, your stream will appear on your store page. Note that There may be a delay up to 5 minutes before the stream is picked up on the store page once you start streaming, so you may want to begin the stream a few minutes early to account for this.


##  Troubleshooting:
  
Q: I don’t see my broadcast on my Steam store page!  
  

  * A.You may need to refresh the product page after a few seconds. We only display the live broadcast once a connection is established. First viewers will take the longest to establish the connection to the broadcaster.  

  * Confirm that you have entered the right appID at <https://steamcommunity.com/broadcast/upload>. The appid is used to connect the stream to the correct game. If the appid is missing, the Steam store product page will not show the stream and it will not be featured on the front page. You will need to enter the appID and regenerate the RTMP token and enter it into your broadcasting software.


##  RTMP Streaming Specs
If your stream is using external software to stream content to Steam, then this section applies. At this time, Steam requires these encoding specs to be set. If you're having issues with videos stuttering, pausing, or not playing back correctly, please check the following:  
  
**Video encoding requirements**  
  

  * Codec: H.264  

  * Profile: High  

  * Level: 4.1  

  * Frame Rate: 30 FPS or 60 FPS  

  * Frame Ratio: 16:9  

  * Keyframe interval: 2 seconds  

  * Maximum bitrate: 7000 kbps CBR

Audio encoding requirements  

  * Codec: AAC-LC  

  * Maximum bitrate: 128 kbps

  
**Streaming Software Notes**  
VMIX: By default, VMIX uses Profile Main and Level 3.0. You must change those settings in order for VMIX to stream correctly to Steam.
##  Using a Multi-streaming Service
  * If you are looking for a simultaneous streaming platform to stream at once to Twitch, Steam, YouTube etc. – Restream.io or LiveU Studio (easylive.io) are great options.  

  * A step-by-step “how to” video for Restream.io is available at <https://support.restream.io/how-to-stream-games-to-steam>  

  * A step-by-step “how to” guide for LiveU Studio is available at <https://studiosupport.liveu.tv/hc/en-us/articles/17094630837659-Steam>


##  Content Rules
Remember to obey the content rules when broadcasting on your product page. Please see [Livestreaming FAQ](https://partner.steamgames.com/doc/store/broadcast/faq) for more details. Valve may moderate streams that violate these rules, or take other action on offending partner accounts, including termination.  

