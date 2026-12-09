---
source: https://partner.steamgames.com/doc/store/testing
timestamp: 2026-12-08
title: store_testing.md
---

Testing On Steam
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Store Presence](https://partner.steamgames.com/doc/store) > [Testing On Steam](https://partner.steamgames.com/doc/store/testing)
##  Overview
In order to properly test your application on Steam, you should understand how Steam delivers files to the user.  
  
Before getting started you should be familiar with all of the concepts outlined in the [Applications](https://partner.steamgames.com/doc/store/application) documentation.
##  Internal Testing Options
You will obviously need to test your application yourself before release and you may have other employees that you wish to grant access to help test. Here are some options for testing with your internal dev team.
##  Option 1: Add employees to your Steamworks account
The best way to enable these employees to test is by adding them to your Steamworks account. By default, the first user created in a Steamworks account is granted administrative permissions and access to the default application being worked on. That user can then add more users to help develop and test the application. You can read more about adding new users in [Managing Your Steamworks Account](https://partner.steamgames.com/doc/gettingstarted/managing_users).
##  Option 2: Request keys
Additionally, you can request keys for a package called "Dev Comp" that will grant immediate access to your application. To learn more about the different types of packages and requesting keys, please see [Packages](https://partner.steamgames.com/doc/store/application/packages).
##  Dev Comp Packages - Important Configuration Note
As a Steamworks developer, you have a special type of packages attached to your publisher group. This package is called a Dev Comp Package, and it controls what appIDs and depotIDs your developer accounts will own automatically when logging into Steam. Just because you have added a new depot to your application or to your build doesn't mean you can test it. You need to ensure that the new depotID is listed in your Dev Comp Package or the package you are using to test your game. You can see the contents of your Dev Comp packages by selecting the application from your Steamworks home page, selecting the "All Associated Packages, DLC, Demos And Tools" link and then selecting the package you wish to view the contents of.  
  
If you are having trouble getting your files to download in Steam, launch "Steam.exe -dev", go to the Console Tab, and enter the command `licenses_for_app <appID>` where <appID> is your appID you are trying to test. This will display the packageID that is being used to determine what content you own for that appID and it should display the depotIDs in that package as well. If you are missing depotIDs, you will need to edit the package to include them. For more information on editing packages, please see [Packages](https://partner.steamgames.com/doc/store/application/packages).
##  External Testing Options - Setting up closed or open testing
  
Setting up pre-release testing is easy and free on Steam, and can be configured to small private tests or large public tests, or any combination. It’s a great way to get feedback and test the user experience through Steam, and does not require you to launch the game into Early Access or provide permanent free access to your testers. These instructions will walk you through providing closed beta access to your community, and ending the beta when you’re ready. If you’re interested in releasing a beta version of your game that any customer can buy, check out [Early Access](https://partner.steamgames.com/doc/store/earlyaccess).   
  
There are two common ways of setting up testing for external audiences:  

  1. Using the Steam Playtest feature.  

  2. Using the main game's App ID with release override keys.


##  Steam Playtest
[Steam Playtest](https://partner.steamgames.com/doc/features/playtest) is a free, low-risk solution to gathering playtest data without the stress of managing email lists and Steam keys or worrying about user reviews, or wishlists. By using a specific associated appID that is linked with, but separate from your main game, you can do the playtesting you need without interfering with your main game.  
  
Steam Playtest lets you easily gate access to your playtest. You can let in as many or as few players as you need, and deactivate the playtest app when you wish.  
  
A Steam Playtest appID has access to the same Steamworks technical features as your main game - but with reduced store and community setup. Instead of having its own separate store page, your Steam Playtest signup will live right on your main game, so that customers can sign up and access the playtest but still Wishlist or Follow the main game.  
  
Check out the [Steam Playtest](https://partner.steamgames.com/doc/features/playtest) documentation for the full set-up instructions, configuration scenarios, best practices and FAQs.
##  Release Override Keys
While Steam Playtest is the preferred method of enabling closed betas on Steam, release override keys are available if you want to manage your playtest off your main game's App ID and have things like NDAs in place. We recommend the following process for this sort of closed beta.  

  1. First, upload a build of your game for your beta testers to play. If you haven't done this yet, check out the instructions [here](https://partner.steamgames.com/doc/sdk/uploading) first and come back to this page later.  

  2. Next, we strongly recommend setting up your [Coming Soon](https://partner.steamgames.com/doc/store/coming_soon) page. This provides a reference opportunity to test your marketing presence against the experience players are having in game. It also provides the Steam Community Hub as an easy place for your community to discuss the game and provide feedback, and makes it easy for users to Wishlist your game.   

  3. Request keys from your “Beta Testing” release override package. Any customer who activates one of those keys can instantly download and play, so don’t hand them out until you’re ready. Take a minute to review the [Steam Key documentation](https://partner.steamgames.com/doc/features/keys) so you know what the rules are and how the key request process works.  

  4. Keep track of the keys you hand out. By default, users who activate a key will own the game forever, but if you want to end beta access or revoke the game from beta testers, that’s fine too. When you’re ready to end beta access, revoke the keys using the [key banning tool](https://partner.steamgames.com/partnerbatchbancdkeys/). You can indicate that you’re banning the keys because of the end of a beta, so users get a friendly message letting them know they’ve lost access. 

Note: If you’d like to provide a different version of the game to different audiences, that’s easy to do. For instance, you might have beta testers playing one branch, but provide Press/Influencer access to a separate branch. Learn more about enabling separate beta branches [here.](https://partner.steamgames.com/doc/store/application/branches)
##  Testing Updates - Build Branches (Betas)
If you want to be able to test updates to a game separately from the live version of the game, you can use build branches to do so. You can assign a particular build to an alternative branch that users can opt in to via the Steam client. You can also password protect these branches if you wish to use them only with select individuals or within your own team.  
  
For more details, please see [Branches Documentation](https://partner.steamgames.com/doc/store/application/branches)
##  Testing DLC
Testing a DLC is very similar to testing a game. The DLC has an AppID, and that AppID needs to be in a Dev Comp package that you own (or acquired with a Key) in order to test. Some DLCs contain content and others are just used as a license check by the game to determine features to unlock. You can toggle the ownership (license) on and off using the Steam Console (launch Steam.exe -console), and then using the command `enable_license`
##  Adding Friends to Test
If you need to add brand-new Steam accounts to your friends list in order to test multiplayer functionality in your game, you will need to take an extra step.  
  
By default, new accounts are limited in how they can participate in the Steam Community (for more details, please see [Limited User Accounts](https://support.steampowered.com/kb_article.php?ref=3330-IAGK-7663)). This will prevent you from sending friend requests from a new Steam account. You can get around this in one of two ways:  

  1. You can initiate the friend request from a non-limited account.  

  2. You can activate a Dev Comp type key for your game on one of the new accounts, which will grant the game to that account and will de-limit that account and allow you to send friend requests from it.


