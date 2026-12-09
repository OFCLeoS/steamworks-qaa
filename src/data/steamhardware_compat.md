---
source: https://partner.steamgames.com/doc/steamhardware/compat
timestamp: 2026-12-08
title: steamhardware_compat.md
---

Steam Deck and Steam Machine Compatibility Review
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steam Hardware](https://partner.steamgames.com/doc/steamhardware) > [Steam Deck and Steam Machine Compatibility Review](https://partner.steamgames.com/doc/steamhardware/compat)
While your title may run great on Steam Deck and Steam Machine without any work from you, it's possible that the different operating system and different form factors may impact the experience.  
  
To this end, we've designed a system to show at a glance how games will play on Deck and Steam Machine, giving developers specific criteria to target, and making it easy for customers to find seamless, comfortable experiences.  
  
At the core of this system is a compatibility review process that's similar in structure to the existing Steam build review process:  
  

  1. Valve will review your game on Steam Deck and Steam Machine, checking it against a specific set of criteria. (See [Compatibility Checklist](https://partner.steamgames.com/doc/steamdeck/compat#DeckCompatibilityChecklist) below.)  

  2. When the review completes, you'll be provided with detailed results through the Steamworks partner site.  

  3. You'll see a preview of how those results are translated into customer-visible compatibility ratings: one rating for Steam Deck, one for Steam Machine, and one for all other compatible SteamOS devices.  

  4. You'll have a week to review these results before they're published.  

  5. Once published, customers will be able to see the results of your compatibility testing on the Steam storefront and in their libraries.  

  6. The results of a compatibility review will not affect whether your game is available to customers on Deck or Machine, but will affect how it is presented.

  
There's significant overlap between the testing criteria for Steam Deck and Steam Machine, such as the tests for controller support, text input, launchers, etc. This has two advantages:   

  1. As a game developer, you have one common set of compatibility to target.  

  2. Any game that is Verified on Steam Deck is guaranteed to be Verified on Steam Machine as well.

  
<https://youtu.be/a8tNvhwkth8>
##  Compatibility Ratings
Many games work great as-is on Deck and Machine. However, some games may require manual user configuration, or may only be relevant to users with specific setups. Other games may not be a good experience due to the shift to a portable form factor or an incompatibility with Steam's software/hardware stack.
Note: Steam Deck and Steam Machine ratings are independent for any given title.
  
The core goal of the compatibility review process is making it clear to customers at a glance which of these groups each game fits into by assigning a badge to each:  
  
  
| ![Verified badge](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/verified_50.png)  | **Verified**  | Your game passes all compatibility checks. No configuration work is required for users to access all game functionality.  |  
| --- | --- | --- |  
| ![Playable badge](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/playable_50_1.png)  | **Playable**  | Your game functions on Deck/Machine, but may require manual work from the user. (Examples: manually selecting a community controller config, requiring the user to manually bring up the on-screen keyboard, or requiring the user to use the touchscreen (on Deck) to navigate a launcher.)  |  
| ![Unsupported badge](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/unsupported_50.png)  | **Unsupported**  | Your game does not function on this device due to incompatibility with Proton or specific hardware components.  |  
| ![Unknown badge](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/unknown_50_1.png)  | **Unknown**  | This game has not completed the compatibility review process. Information about how the game will play on this device is unavailable.  |  
  
Once results are published, users will see the appropriate compatibility badge when browsing games in both the store and the library. These badges are designed to help users quickly identify the experiences that are right for their goals and setup while browsing.  
  
![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/4_categories_1.png)
##  Compatibility Checklist
  
In order to receive the ![Verified badge](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/verified_18.png) **Verified** badge, you need to meet all of the following criteria, aimed at helping customers feel comfortable playing your game on these devices. Most failures in this category will cause your game to appear with a ![Playable badge](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/playable_18.png) **Playable** badge.
##  Requirements for Steam Deck and Steam Machine
  
**Input**  

  * **Controller Support** :   

    * On Steam Deck, your game must support Steam Deck's physical controls. On Steam Machine, your game must support Steam Controller's inputs (essentially the same inputs as Steam Deck).  

    * The default controller configuration must provide users with the ability to access all content.  

    * Players must not need to adjust any in-game settings in order to enable controller support or this configuration.
  * **Controller Glyphs** : On-screen glyphs must match the inputs being used, whether it's Deck, Steam Controller, or Xbox glyphs. Mouse and keyboard glyphs should not be shown if they are not the active input. Interacting with any Deck or Steam Controller inputs using the default configuration must not show non-controller glyphs. (_Recommendations: We strongly recommend using the[SteamInput API](https://partner.steamgames.com/doc/api/isteaminput), which will automatically show the correct glyphs regardless of which input device the user is using._)  

  * **Text Input** : if your game requires text input (e.g. for naming a character or a save file), you must either use a [Steamworks API for text entry](https://partner.steamgames.com/doc/steamdeck/recommendations#Input) to open the on-screen keyboard for players using a controller, or have your own built-in entry that allows users to enter text in their language using only a controller.

  
**Performance**  

  * **Default Configuration** : the game must ship with a default configuration that results in a playable framerate. On Steam Deck, this is 30fps at 800p, and on Steam Machine this is 30fps at 1080p.

  
**Seamlessness**  

  * **No Device Compatibility Warnings** : the app must not present the user with information that the Deck/Machine software (ie., specific Linux distribution) or hardware (ie., GPU) is unsupported.  

  * **Launchers** : for games with launchers, those launchers also must meet the requirements listed here, including full navigability with a controller. (_Recommendations: We recommend strongly against requiring the user to navigate a launcher to play your game._)

  
**Proton Requirements**  

  * Proton is a Windows compatibility layer. On Deck and Machine, games without native Linux builds will be run through Proton, a set of tools that will automatically take your current Windows executable and game data and run them on Steam Deck and Steam Machine's Linux-based OS.  

  * Proton is a work in progress, and it's possible that your game may not yet be fully supported. If your game's compatibility review turns up blocking bugs or performance problems specific to Proton, those issues will be added to our internal issue tracking system and your game will appear with an ![Unsupported badge](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/unsupported_18.png) **Unsupported** badge. Once the issues have been resolved, we'll automatically notify you and re-test your game.


##  Steam Deck Specific Requirements
_Note: Display tests are not performed for Steam Machine because resolution and text size could vary depending on the size and type of display being used._  
  
**Display**  

  * **Resolution Support** : the game must run at a resolution supported by Steam Deck. (_Recommendations: Whenever possible, we recommend you support the Deck's native resolutions of 1280x800 (preferred) or 1280x720._)  

  * **Text Legibility** : Interface text must be easily readable at a distance of 12 inches/30 cm from the screen. In other words, the smallest on-screen font character should never fall below 9 pixels in height at 1280x800. (_Recommendations: We expect Steam Deck will be used in a wide variety of lighting and physical configurations, such as being connected to a TV, monitor or keyboard. We recommend supporting user-configurable text size and, when possible, contrast. While 9px is the absolute minimum text size for approval, we recommend aiming for 12px whenever possible._)


##  Library And Steam Store
##  Library
A user's library on Steam Deck and Steam Machine is an extension of their existing library, and vice versa. All games a customer owns will automatically appear in their library on the device when they first log in. Games purchased on any device will appear in their library on other devices.  
  
As on other platforms, customers can filter and sort their library by name, installed state, etc. In addition to these common options, on Steam Deck users can sort and filter by Deck compatibility, and Machine users by Machine compatibility.
##  Steam Store On Deck and Machine
  
The Steam Store is easily accessible on Steam Deck and Steam Machine and includes all Steam store functionality and products available in the customer's region. Customers browsing the Steam store on these devices aren't prevented from viewing or purchasing content that may not work well on their device (examples: VR titles on Deck, keyboard-centric games). In these cases, store pages provide details based on the compatibility review about what customers can expect if they do try to run these products on a Deck or Machine.  
  
![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/TF2.jpg)
###### Image caption (left): The game details for an app has a section for "Steam Deck Compatibility" that shows the compatibility group. On a Steam Machine, this would show Steam Machine compatibility.  
Image caption (right): Users can inspect the compatibility rating on any app for a detailed breakdown of the experience they can expect. This information is presented to customers as a result of Valve's testing process.
##  Compatibility Review Process
  
There are three different ways a game can be added to the testing queue:  
  

  * When a back-catalog title meets certain automated heuristics, it will automatically be added to the review queue with no need for you to submit a manual request.  

  * When Valve identifies a game as important to Steam Hardware customers, we may sometimes add games to the review queue with no need for you to submit a manual request.  

  * Partners can manually request a review for an upcoming or a back-catalog title by using the "Steam Hardware Compatibility Review" link in the Technical Tools sections of your app landing page. (Note: This is not available to all partners. We're increasing the number of partners with access over time.)

  
When a compatibility review for your game completes, you'll receive an automated email, similar to store page and build review notifications. At the same time, detailed point-by-point information will be available for review on the Steamworks partner site. There are three hardware configurations we test (Steam Deck, Steam Machine, and third-party SteamOS gaming devices) and you'll be able to see the detailed test breakdown and the customer-facing compatibility rating for each device.  
  
Once this happens, you have a few options:  
  

  * You can choose to publish the compatibility review results. (Publishing these results is separate from and will not interfere with publishing your store or Steamworks settings.)  

  * If you want to make changes in response to the test results (eg., adding a default controller configuration, hooking up a keyboard API call, etc.), you can publish a new build and request a re-review.  

  * If you believe there are errors in the test results, you can respond to the test results directly through the partner site to ask for or present additional information.

  
If you take no action, after approximately one week your review results will automatically be published and show up on your game detail page as the "results of Valve's testing" (see "Steam Store on Deck and Machine" section above).  
  
![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/game_pre_review.jpg)  
![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/game_post_review.jpg)
###### Image caption: the app details page and the detailed compatibility results overlay, before and after publishing compatibility test results.
##  Adding a Steam Event Post
You may want to provide customers with extra details about your game's Steam Hardware compatibility, or share your plans. One way to share such information is by posting a Steam Event about your game's compatibility, and have that link included in your game's Steam Hardware compatibility detail display.  
  
Here is how you set it up:  

  * Make a new Steam Announcement post from your game's community hub, sharing the extra details about compatibility.  

  * Publish that post, and copy the URL.  

  * Paste that event URL into the Steam Hardware Compat Info field. You'll find that in the Basic Info tab of your product's Edit Store Page tools.

  
The Steam Hardware compatibility detail display for your game on Steam Deck/Machine and on Steam on Desktop will direct customers to view the post.  
  
![deck_compat_developer_post_desktop_1.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/deck_compat_developer_post_desktop_1.png)
##  FAQ
  
**What application types are eligible for compatibility review?**  
At this time, this process is only available for games. There is no compatibility review process for other app types, e.g. demos, DLC, tools, or soundtracks, other than in exceptional cases.  
  
**How long does it take to complete a compatibility review once my game is in the queue?**  
We're aiming for compatibility reviews to be completed and results available to partners within a week of submission. We expect review time will fluctuate based on the current size and complexity of the other titles in the queue.  
  
**Will the compatibility review process, or my test results, affect my normal Steam release?**  
No, the compatibility review queue is entirely separate from the normal Steam release review process. Your release eligibility is unaffected by both your state in the compatibility review process (not yet in the queue, actively being reviewed, or completed) as well as, if completed, your final compatibility categorization.  
  
**Can I get my game reviewed for compatibility before the initial release?**  
Yes, you can request compatibility reviews for unreleased titles.  
  
**I don't see a way to manually submit my released titles for review. How can I get my released games reviewed?**  
We're working our way through the catalog of released games, prioritizing the games most played by owners of Steam hardware. When we get to your game, we'll automatically review it and let you know the results. See [Compatibility Review Process](https://partner.steamgames.com/doc/steamhardware/compat#process) above for details.  
  
**Do I have to complete a normal release/build review before requesting a compatibility review?**  
Yes, we require your game has successfully completed a standard build review before you request a compatibility review.   
  
**If I update my game after the initial compatibility results have been published, can I request my game be reviewed again?**  
Yes, you can submit a support ticket requesting your game be reviewed again and an updated report will be submitted. Whenever there's new information, whether it's a new build or reports from internal QA or data from users, we're happy to retest to make sure customers continue to have the most accurate data as your game changes.  
  
**Can I request the compatibility review from a specific branch?**  
Yes, when submitting your game for compatibility review, you can select which branch you'd like to be reviewed. If you don't specify a branch, we'll test the default branch for your game.  
  
**Are there new requirements for Deck/Machine-specific store or library assets?**  
No, there are no additional asset requirements for Deck or Machine.  
  
**I believe my game isn't a good fit for Deck / Machine. Can I stop my game from showing up in the store and library on Deck or Machine?**  
Removing products available on Steam from the Deck/Machine store or library isn't a supported feature. These devices are an extension of Steam, so customers both expect and have access to the same store and library that they would on any other PC.  
  
**Can you hold off on publishing my compatibility test results until we fix some of the issues you found, or until we complete an optimization pass, or until our internal QA department completes their own tests?**  
If you receive your compatibility test results and submit a new build of your game that addresses those issues before the results are published, we will delay publication of your results and retest your new build. We don't support delaying the publishing of compatibility test results for future work.  
  
The compatibility review program is a service to help customers understand the type of experience they can expect to have with a game before launching it on Deck or Machine. To that end, we think it's critical that customers see, as quickly as possible, the data that reflects the current state of any game.  
  
Whenever there's new information, whether it's a new build or reports from internal QA or data from users, we're happy to retest to make sure customers continue to have the most accurate data as your game changes.  
  
If you believe the test results you're previewing contain inaccurate data for the current build, please reach out to us using the tools on the Steamworks site. As mentioned above, our primary goal here is making sure the data customers are seeing is accurate and helpful.  
  
**What does it mean when a compatibility test says one of my games is currently Unsupported on Deck or Machine?**  
Almost always, an **Unsupported** rating comes from one of two issues:  

  * Your game relies on a piece of middleware or technology that Deck/Machine doesn't currently support. Some anti-cheat providers are currently unsupported, for example, as are some media codecs used for video or audio. While we're constantly improving the range of software these devices support, if we don't yet support middleware that's required for part or all of your game to function, your game will be considered Unsupported.  

  * Your game relies on a piece of Windows functionality that is not yet implemented fully in Proton. Proton is an ongoing project, and improving over time. When we encounter in-game issues during testing, we make a note, and will double back to retest your game as soon as we're able to add the required functionality to Proton.

  
Your compatibility report includes a complete list of tests run for each game. Any issues with Proton or middleware will be called out as well as the specific test they failed and, in most cases, a tracking number for the bug in question.  
  
**When my compatibility review is completed, who receives the email notification?**  
We send the email notification to all users who have submitted build or compatibility test requests for the game who still have access through your partner account. We also send the email to all communications accounts associated with your partner group. If we don't find communications accounts we email the Actual Authority for your partner.  
  
In other words, you can enable compatibility email notifications for any user in your organization by making sure they have the "receive communications" flag set for their account. For additional information on user permissions, please see the documentation for [Granting Permissions](https://partner.steamgames.com/doc/gettingstarted/managing_users#4).  
  
**I didn't request a re-review for my already-reviewed title, but got a notification that a new review was completed anyway. Why did this re-review happen?**  
Valve will automatically re-review titles in a number of circumstances. For example:  

  * We've released, or are preparing to release, a new version of Proton. New Proton releases come with new features and bug fixes, and we want to update the compatibility report/results to reflect the new version. (In the case of regressions, where we determine the new version of Proton introduces an issue for your title, your title will continue to run on the best available stable version of Proton until the issue is resolved.)  

  * We've added new tests to the compatibility review process and are re-reviewing to make sure titles have a full set of data. (For example, we recently added a test to determine how titles interact with external frame limiters. This test doesn't affect the compatibility category of your title, but exists so we can provide better guidance to users for games that use their own internal 30 FPS framerate lock, e.g. fighting games.)  

  * We've received reports from users or the developers that our test data was inaccurate or incomplete.

  
These automatic retest reports contain identical information to and behave the same as partner-initiated reports: you'll get an automatic notification email when they're submitted, and can then choose to publish, make changes in response, or let the results auto-publish.  
  
**If my game has a native Linux version and is selected for review heuristically, will the compatibility review take place on the Linux build or under Proton?**  
By default, we will test a Linux build if one is available. If the Linux build fails compatibility tests or otherwise experiences significant issues, we'll then test the Windows build of your game running under Proton. Our goal is for customers to have the smoothest experience possible on these devices, so we'll submit whichever set of test results is more favorable.  
  
Your compatibility test results will specify what runtime they were generated on. You can see details in the "Details" section of your report under the "Recommended Runtime" field.  
  
If you believe we tested the wrong version of your product, you can always submit for a re-review and specify the platform you'd like us to test.  
  
**Are there other, non-blocking recommendations for my game to play great on Deck or Machine?**  
While every point listed in the [Compatibility Checklist](https://partner.steamgames.com/doc/steamdeck/compat#CompatibilityChecklist) section on this page is required for a game to be certified as ![Verified badge](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/verified_18.png) **Verified** , we have an additional set of technical recommendations that do not affect compatibility badging. These recommendations are designed to help customers feel more comfortable, improve battery life and performance, etc. and can be viewed in our [recommendations documentation](https://partner.steamgames.com/doc/steamdeck/recommendations).
