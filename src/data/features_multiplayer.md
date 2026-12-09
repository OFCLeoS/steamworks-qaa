---
source: https://partner.steamgames.com/doc/features/multiplayer
timestamp: 2026-12-08
title: features_multiplayer.md
---

Multiplayer
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Multiplayer](https://partner.steamgames.com/doc/features/multiplayer)
##  Overview
Steam started as a multiplayer gaming platform with the release of Counter-Strike 1.6 and multiplayer has always been a huge focus. Steam provides many different features and APIs to improve the multiplayer experience for developers and customers alike. With these features you can easily allow players to find and play with each other using the Steam Matchmaking APIs, or use the Steam Game Servers API to provide persistent dedicated servers that your players can create communities around.  
  
To facilitate multiplayer games on Steam, there are many options available and different paths to take. Before starting you will want to have the following questions answered:
#### Does your game already have networking?
If your game is peer-to-peer then all you need to do is integrate [Steam Matchmaking & Lobbies](https://partner.steamgames.com/doc/features/multiplayer#matchmaking) with your networking to provide a great experience for Steam users.
#### Do you want your game to be Peer-to-peer based or server based?
Depending on the type of game one or the other will likely make your game more enjoyable for users.  
  
If your game is highly competitive like an esport then we recommend that you use [Steam Game Servers](https://partner.steamgames.com/doc/features/multiplayer#gameservers).  
  
If your game has smaller party sizes, you'll likely want to use [Steam Matchmaking & Lobbies](https://partner.steamgames.com/doc/features/multiplayer#matchmaking) and [Steam Peer-to-peer Networking](https://partner.steamgames.com/doc/features/multiplayer#networking).
#### Do you want voice chat?
The [Steam Voice](https://partner.steamgames.com/doc/features/voice) APIs provide almost everything you need to implement voice chat quick and easily. It does not network the recorded audio by itself, so you'll still need to send this data to other users using something like [Steam Peer-to-peer Networking](https://partner.steamgames.com/doc/features/multiplayer#networking) or [Steam Game Servers](https://partner.steamgames.com/doc/features/multiplayer#gameservers).
##  What is available?
##  Steam Matchmaking & Lobbies
This provides the backbone for getting players playing together. The lobby system is most common when you have players get together before actually starting the game session. Matchmaking and lobbies do not provide networking features, you'll want to use something like [Steam Peer-to-peer Networking](https://partner.steamgames.com/doc/features/multiplayer#networking) or [Steam Game Servers](https://partner.steamgames.com/doc/features/multiplayer#gameservers), or the networking that your engine provides along side.  
  
You can read more about it in the [Steam Matchmaking & Lobbies](https://partner.steamgames.com/doc/features/multiplayer/matchmaking) documentation.
##  Steam Peer-to-peer Networking
This provides peer-to-peer networking for small groups of players.  
  
You can read more about it in the [Steam Networking](https://partner.steamgames.com/doc/features/multiplayer/networking) documentation.
##  Steam Game Servers
The Steam Game Servers API provides everything you need to create dedicated servers for your game. You can host these game servers yourself, or allow your community to host them for you. This is the best choice for highly competitive games (such as Dota 2) or games with persistent servers that keep running even after all players leave (such as Team Fortress 2).  
  
You can read more about it in the [Game Servers](https://partner.steamgames.com/doc/features/multiplayer/game_servers) documentation.
