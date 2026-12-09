---
source: https://partner.steamgames.com/doc/steamhardware/steamframe/apk_upload
timestamp: 2026-12-08
title: steamhardware_steamframe_apk_upload.md
---

How to upload Android APKs to Steam
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steam Hardware](https://partner.steamgames.com/doc/steamhardware) > [Steam Frame](https://partner.steamgames.com/doc/steamhardware/steamframe) > [How to upload Android APKs to Steam](https://partner.steamgames.com/doc/steamhardware/steamframe/apk_upload)
Deploying builds to Steam is much like doing so for any [supported platform](https://partner.steamgames.com/doc/store/application/platforms).
##  Step 1 - Setup New App
Follow these [general instructions](https://partner.steamgames.com/doc/sdk/uploading#Initial_Setup_New_App) for setting up a new app on Steam.  
  
Then from your **App Admin** page, click **Edit Steamworks Settings** under **Technical Tools**.  
  
![steamworks_settings.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/steamworks_settings.png)
##  Step 2 - Set Supported Operating Systems
Navigate to the **Application > General** tab for your app, and check **Android** under **Supported Operating Systems**. This indicates compatibility on the store page.  
  
![steam_app_general.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/steam_app_general.png)  
  
![android_supported_platforms.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/android_supported_platforms.png)
##  Step 3 - Configure Depot
Navigate to the **SteamPipe > Depots** tab for your app. If this is an Android only app you will be editing the default depot, otherwise you will want to [create](https://partner.steamgames.com/doc/store/application/depots) a new Android-specific depot.  
  
Click **Edit** under **Configuring Depots** on the depot you will be adding the APK to. Set **Operating System** to **Android**.  
  
![android_depot_os.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/android_depot_os.png)  
  

  * Features like **Language** allows you to use different OBBs, etc. for different languages.  

  * The presence of an **Android** depot is what allows you to install and launch APKs via **Lepton**.  

  * Be sure to click **Save** after making changes here.  

  * Any newly defined depots will need to be included in a package to grant you ownership of them. Each game on Steam should have a **Developer Comp** package which is automatically granted to the accounts listed within your publisher group. You can add the new depots to that package (and/or other packages that should have these depots) on the **Associated Packages & DLC** page.


When you are ready to ship to all customers, you must add the new depot(s) to your default store package. Click the package at the top of your game's landing page, then Add/Remove Depots.
##  File layout
Game files should be laid out with a top-level **.apk** that is listed as the **Executable** in the launch options for the app in Steamworks. It is possible to have multiple **.apk** 's, each with their own launch option.  
  
Extra files packaged as **.obb** files should be bundled in a directory called **obb** , organized as follows:  

my_game.apk obb/content_001.obb obb/content_002.obb 
##  Step 4 - Add Launch Option
Navigate to **Installation > General Installation** and click **Add new launch option**.  
Set your APK as the **Executable** , and set the **Operating System** to **Android**.  
  
![android_launch_options.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/android_launch_options.png)
##  Step 5 - Steam Cloud
Navigate to the **Application > Steam Cloud** tab for your app, and follow [these instructions](https://partner.steamgames.com/doc/features/cloud) for setting quota, etc.  
  
Click **Add New Auto-Cloud Path** if needed, and select **AndroidExternalData** for the **Root** , and set **Subdirectory** such that the **Preview** text below matches the path on Android to your save data directory.  
  
![android_cloud.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/android_cloud.png)  
  
Finally, Set **OS** to **Android**.
##  Testing
If you have builds for multiple platforms, choose the **Compatibility Tool** in Steam app **Properties** , to select which variant gets downloaded and launched.  
  
![steamframe-properties.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/steamframe-properties.png)  
  
![steamframe-compat.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/steamframe-compat.png)
