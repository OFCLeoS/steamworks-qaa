---
source: https://partner.steamgames.com/doc/features/error_reporting
timestamp: 2026-12-08
title: features_error_reporting.md
---

Steam Error Reporting
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Steam Error Reporting](https://partner.steamgames.com/doc/features/error_reporting)
**Note:** Steam Error Reporting is nearing its End-Of-Lifetime and only limited support is available. Additionally, it is only available for Windows 32-bit applications.
##  Overview
If Steam error reporting is implemented then Steam will automatically upload mini dumps of any exception after 10 similar exceptions are thrown.  
  
You can view the details of each crash on the [Error Reports](https://partner.steamgames.com/errors) page of the Steamworks Partner backend.  
  
Mini-dumps are always stored locally on the computer before they are uploaded to Steam. If you need to examine one directly, you should be able to find it in the games install directory.
##  How to Implement
Steam error reporting is easy to use if you're already using [Structured Exception Handling](https://msdn.microsoft.com/en-us/library/windows/desktop/ms680657\(v=vs.85\).aspx).  
  
You must hook up the Win32 [_set_se_translator](https://msdn.microsoft.com/en-us/library/5z4bw5h5.aspx) function which calls a function you create to handle the minidump. In that function you can use [SteamAPI_SetMiniDumpComment](https://partner.steamgames.com/doc/api/steam_api#SteamAPI_SetMiniDumpComment) and [SteamAPI_WriteMiniDump](https://partner.steamgames.com/doc/api/steam_api#SteamAPI_WriteMiniDump) to notify Steam about the impending crash.
##  Example
#ifdef _WIN32 #include <Windows.h> void MiniDumpFunction( unsigned int nExceptionCode, EXCEPTION_POINTERS *pException ) { // You can build and set an arbitrary comment to embed in the minidump here, // maybe you want to put what level the user was playing, how many players on the server, // how much memory is free, etc... SteamAPI_SetMiniDumpComment( "Minidump comment: SteamworksExample.exe/n" ); // The 0 here is a build ID, we don't set it. // Note that values larger than ten million (10,000,000) will cause error reporting to fail. SteamAPI_WriteMiniDump( nExceptionCode, pException, 0 ); } int RealMain( HINSTANCE hInstance, LPSTR lpCmdLine, int nCmdShow ) { __debugbreak(); return 0; } int APIENTRY WinMain( HINSTANCE hInstance, HINSTANCE hPrevInstance, LPSTR lpCmdLine, int nCmdShow ) { // All we do here is call the real main function after setting up our se translator // this allows us to catch exceptions and report errors to Steam. // // Note that you must set your compiler flags correctly to enable structured exception  // handling in order for this particular setup method to work. if ( IsDebuggerPresent() ) { // We don't want to mask exceptions (or report them to Steam!) when debugging. // If you would like to step through the exception handler, attach a debugger // after running the game outside of the debugger. return RealMain( lpCmdLine, hInstance, nCmdShow ); } _set_se_translator( MiniDumpFunction ); try // this try block allows the SE translator to work { return RealMain( hInstance, lpCmdLine, nCmdShow ); } catch( ... ) { return -1; } } #endif
##  Requirements
The error reporting API currently only supports 32-bit applications on Windows.
