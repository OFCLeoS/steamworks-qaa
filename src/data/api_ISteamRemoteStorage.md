---
source: https://partner.steamgames.com/doc/api/ISteamRemoteStorage
timestamp: 2026-12-08
title: api_ISteamRemoteStorage.md
---

ISteamRemoteStorage Interface
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steamworks API Reference](https://partner.steamgames.com/doc/api) > [ISteamRemoteStorage Interface](https://partner.steamgames.com/doc/api/ISteamRemoteStorage)
Provides functions for reading, writing, and accessing files which can be stored remotely in the Steam Cloud.  
  
See [Steam Cloud](https://partner.steamgames.com/doc/features/cloud) for more information.
##  Member Functions
Member functions for `ISteamRemoteStorage` are called through the global accessor function `SteamRemoteStorage()`.
##  BeginFileWriteBatch
bool BeginFileWriteBatch( );
  
Use this along with [EndFileWriteBatch](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EndFileWriteBatch) to wrap a set of local file writes/deletes that should be considered part of one single state change. For example, if saving game progress requires updating both `savegame1.dat` and `maxprogress.dat`, wrap those operations with calls to `BeginFileWriteBatch` and `EndFileWriteBatch`.  
  
These functions provide a hint to Steam which will help it manage the app's Cloud files. Using these functions is optional, however it will provide better reliability.  
  
Note that the functions may be used whether the writes are done using the `ISteamRemoteStorage` API, or done directly to local disk (where AutoCloud is used).   
  
**Returns:** bool  
**true** if the write batch was begun, **false** if there was a batch already in progress.   
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageDeletePublishedFileResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageDeletePublishedFileResult_t) call result.
##  EndFileWriteBatch
bool EndFileWriteBatch( );
  
Use this along with [BeginFileWriteBatch](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#BeginFileWriteBatch) - see that documentation for more details.  
  
**Returns:** bool  
**true** if the write batch was ended, **false** if there was no batch already in progress.
##  FileDelete
bool FileDelete( const char *pchFile );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  | The name of the file that will be deleted.  |  
  
Deletes a file from the local disk, and propagates that delete to the cloud.  
  
This is meant to be used when a user actively deletes a file. Use [FileForget](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileForget) if you want to remove a file from the Steam Cloud but retain it on the users local disk.  
  
When a file has been deleted it can be re-written with [FileWrite](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileWrite) to reupload it to the Steam Cloud.  
  
**Returns:** bool  
**true** if the file exists and has been successfully deleted; otherwise, **false** if the file did not exist.
##  FileExists
bool FileExists( const char *pchFile );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  | The name of the file.  |  
  
Checks whether the specified file exists.  
  
**Returns:** bool  
**true** if the file exists; otherwise, **false**.
##  FileForget
bool FileForget( const char *pchFile );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  | The name of the file that will be forgotten.  |  
  
Deletes the file from remote storage, but leaves it on the local disk and remains accessible from the API.  
  
When you are out of Cloud space, this can be used to allow calls to [FileWrite](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileWrite) to keep working without needing to make the user delete files.  
  
How you decide which files to forget are up to you. It could be a simple Least Recently Used (LRU) queue or something more complicated.  
  
Requiring the user to manage their Cloud-ized files for a game, while is possible to do, it is never recommended. For instance, "Which file would you like to delete so that you may store this new one?" removes a significant advantage of using the Cloud in the first place: its transparency.  
  
Once a file has been deleted or forgotten, calling [FileWrite](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileWrite) will resynchronize it in the Cloud. Rewriting a forgotten file is the only way to make it persisted again.  
  
**Returns:** bool  
**true** if the file exists and has been successfully forgotten; otherwise, **false**.
##  FilePersisted
bool FilePersisted( const char *pchFile );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  | The name of the file.  |  
  
Checks if a specific file is persisted in the steam cloud.  
  
**Returns:** bool  
**true** if the file exists and the file is persisted in the Steam Cloud.  
**false** if [FileForget](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileForget) was called on it and is only available locally.
##  FileRead
int32 FileRead( const char *pchFile, void *pvData, int32 cubDataToRead );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  | The name of the file to read from.  |  
| **pvData**  | void *  | The buffer that the file will be read into. This buffer must be at least the same size provided to `cubDataToRead`.  |  
| **cubDataToRead**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  | The amount of bytes to read. Generally obtained from [GetFileSize](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetFileSize) or [GetFileTimestamp](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetFileTimestamp).  |  
  
Opens a binary file, reads the contents of the file into a byte array, and then closes the file.  
  
**NOTE:** This is a synchronous call and as such is a will block your calling thread on the disk IO, and will also block the SteamAPI, which can cause other threads in your application to block. To avoid "hitching" due to a busy disk on the client machine using [FileReadAsync](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileReadAsync), the asynchronous version of this API is recommended.  
  
**Returns:** [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  
The number of bytes read.  
  
Returns **0** if the file doesn't exist or the read fails.
##  FileReadAsync
SteamAPICall_t FileReadAsync( const char *pchFile, uint32 nOffset, uint32 cubToRead );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  | The name of the file to read from.  |  
| **nOffset**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | The offset in bytes into the file where the read will start from. **0** if you're reading the whole file in one chunk.  |  
| **cubToRead**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | The amount of bytes to read starting from `nOffset`.  |  
  
Starts an asynchronous read from a file.  
  
The offset and amount to read should be valid for the size of the file, as indicated by [GetFileSize](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetFileSize) or [GetFileTimestamp](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetFileTimestamp).  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageFileReadAsyncComplete_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageFileReadAsyncComplete_t) call result.  
Returns [k_uAPICallInvalid](https://partner.steamgames.com/doc/api/steam_api#k_uAPICallInvalid) under the following conditions:  

  * You tried to read from invalid path or filename. Because Steam Cloud is cross platform the files need to have valid names on all supported OSes and file systems. See Microsoft's documentation on [Naming Files, Paths, and Namespaces](https://msdn.microsoft.com/en-us/library/windows/desktop/aa365247\(v=vs.85\).aspx).  

  * The file doesn't exist.  

  * `cubDataToRead` is <= 0 bytes. You need to be able to read something!  

  * The combination of `pvData` and `cubDataToRead` would read past the end of the file.  

  * You have an async read in progress on this file already.

  
Upon completion of the read request you will receive the call result, if the value of `m_eResult` within the call result is [k_EResultOK](https://partner.steamgames.com/doc/api/steam_api#k_EResultOK) you can then call [FileReadAsyncComplete](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileReadAsyncComplete) to read the requested data into your buffer. The `hReadCall` parameter should match the return value of this function, and the amount to read should generally be equal to the amount requested as indicated by `m_nOffset` and `m_cubRead`.
##  FileReadAsyncComplete
bool FileReadAsyncComplete( SteamAPICall_t hReadCall, void *pvBuffer, uint32 cubToRead );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **hReadCall**  | [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t)  | The call result handle obtained from [RemoteStorageFileReadAsyncComplete_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageFileReadAsyncComplete_t).  |  
| **pvBuffer**  | void *  | The buffer that the file will be read into.  |  
| **cubToRead**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | The number of bytes to copy. This should usually be the `m_cubRead` value from [RemoteStorageFileReadAsyncComplete_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageFileReadAsyncComplete_t)  |  
  
Copies the bytes from a file which was asynchronously read with [FileReadAsync](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileReadAsync) into a byte array.  
  
This should never be called outside of the context of a [RemoteStorageFileReadAsyncComplete_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageFileReadAsyncComplete_t) call result.  
  
**Returns:** bool  
**true** if the file was successfully read.  
  
Otherwise, **false** under the following conditions:  

  * The handle passed to `hReadCall` is invalid.  

  * The read failed as indicated by `m_eResult` in [RemoteStorageFileReadAsyncComplete_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageFileReadAsyncComplete_t), you shouldn't have called this.  

  * The buffer provided to `pvBuffer` isn't big enough.


##  FileShare
SteamAPICall_t FileShare( const char *pchFile );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  |   |  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageFileShareResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageFileShareResult_t) call result.
##  FileWrite
bool FileWrite( const char *pchFile, const void *pvData, int32 cubData );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  | The name of the file to write to.  |  
| **pvData**  | const void *  | The bytes to write to the file.  |  
| **cubData**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  | The number of bytes to write to the file. Typically the total size of `pvData`.  |  
  
Creates a new file, writes the bytes to the file, and then closes the file. If the target file already exists, it is overwritten.  
  
**NOTE:** This is a synchronous call and as such is a will block your calling thread on the disk IO, and will also block the SteamAPI, which can cause other threads in your application to block. To avoid "hitching" due to a busy disk on the client machine using [FileWriteAsync](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileWriteAsync), the asynchronous version of this API is recommended.  
  
**Returns:** bool  
**true** if the write was successful.  
  
Otherwise, **false** under the following conditions:  

  * The file you're trying to write is larger than 100MiB as defined by [k_unMaxCloudFileChunkSize](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_unMaxCloudFileChunkSize).  

  * `cubData` is less than **0**.  

  * `pvData` is **NULL**.  

  * You tried to write to an invalid path or filename. Because Steam Cloud is cross platform the files need to have valid names on all supported OSes and file systems. See Microsoft's documentation on [Naming Files, Paths, and Namespaces](https://msdn.microsoft.com/en-us/library/windows/desktop/aa365247\(v=vs.85\).aspx).  

  * The current user's Steam Cloud storage quota has been exceeded. They may have run out of space, or have too many files.  

  * Steam could not write to the disk, the location might be read-only.


##  FileWriteAsync
SteamAPICall_t FileWriteAsync( const char *pchFile, const void *pvData, uint32 cubData );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  | The name of the file to write to.  |  
| **pvData**  | const void *  | The bytes to write to the file.  |  
| **cubData**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | The number of bytes to write to the file. Typically the total size of `pvData`.  |  
  
Creates a new file and asynchronously writes the raw byte data to the Steam Cloud, and then closes the file. If the target file already exists, it is overwritten.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageFileWriteAsyncComplete_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageFileWriteAsyncComplete_t) call result.  
Returns [k_uAPICallInvalid](https://partner.steamgames.com/doc/api/steam_api#k_uAPICallInvalid) under the following conditions:  

  * The file you're trying to write is larger than 100MiB as defined by [k_unMaxCloudFileChunkSize](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_unMaxCloudFileChunkSize).  

  * `cubData` is less than **0**.  

  * `pvData` is **NULL**.  

  * You tried to write to an invalid path or filename. Because Steam Cloud is cross platform the files need to have valid names on all supported OSes and file systems. See Microsoft's documentation on [Naming Files, Paths, and Namespaces](https://msdn.microsoft.com/en-us/library/windows/desktop/aa365247\(v=vs.85\).aspx).  

  * The current user's Steam Cloud storage quota has been exceeded. They may have run out of space, or have too many files.


##  FileWriteStreamCancel
bool FileWriteStreamCancel( UGCFileWriteStreamHandle_t writeHandle );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **writeHandle**  | [UGCFileWriteStreamHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCFileWriteStreamHandle_t)  | The file write stream to cancel.  |  
  
Cancels a file write stream that was started by [FileWriteStreamOpen](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileWriteStreamOpen).  
  
This trashes all of the data written and closes the write stream, but if there was an existing file with this name, it remains untouched.  
  
**Returns:** bool
##  FileWriteStreamClose
bool FileWriteStreamClose( UGCFileWriteStreamHandle_t writeHandle );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **writeHandle**  | [UGCFileWriteStreamHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCFileWriteStreamHandle_t)  | The file write stream to close.  |  
  
Closes a file write stream that was started by [FileWriteStreamOpen](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileWriteStreamOpen).  
  
This flushes the stream to the disk, overwriting the existing file if there was one.  
  
**Returns:** bool  
**true** if the file write stream was successfully closed, the file has been committed to the disk.  
**false** if `writeHandle` is not a valid file write stream.
##  FileWriteStreamOpen
UGCFileWriteStreamHandle_t FileWriteStreamOpen( const char *pchFile );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  | The name of the file to write to.  |  
  
Creates a new file output stream allowing you to stream out data to the Steam Cloud file in chunks. If the target file already exists, it is not overwritten until [FileWriteStreamClose](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileWriteStreamClose) has been called.  
  
To write data out to this stream you can use [FileWriteStreamWriteChunk](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileWriteStreamWriteChunk), and then to close or cancel you use [FileWriteStreamClose](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileWriteStreamClose) and [FileWriteStreamCancel](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileWriteStreamCancel) respectively.  
  
**Returns:** [UGCFileWriteStreamHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCFileWriteStreamHandle_t)  
Returns [k_UGCFileStreamHandleInvalid](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_UGCFileStreamHandleInvalid) under the following conditions:  

  * You tried to write to an invalid path or filename. Because Steam Cloud is cross platform the files need to have valid names on all supported OSes and file systems. See Microsoft's documentation on [Naming Files, Paths, and Namespaces](https://msdn.microsoft.com/en-us/library/windows/desktop/aa365247\(v=vs.85\).aspx).  

  * The current user's Steam Cloud storage quota has been exceeded. They may have run out of space, or have too many files.


##  FileWriteStreamWriteChunk
bool FileWriteStreamWriteChunk( UGCFileWriteStreamHandle_t writeHandle, const void *pvData, int32 cubData );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **writeHandle**  | [UGCFileWriteStreamHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCFileWriteStreamHandle_t)  | The file write stream to write to.  |  
| **pvData**  | const void *  | The data to write to the stream.  |  
| **cubData**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  | The size of `pvData` in bytes.  |  
  
Writes a blob of data to the file write stream.  
  
**Returns:** bool  
**true** if the data was successfully written to the file write stream.  
**false** if `writeHandle` is not a valid file write stream, `cubData` is negative or larger than [k_unMaxCloudFileChunkSize](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_unMaxCloudFileChunkSize), or the current user's Steam Cloud storage quota has been exceeded. They may have run out of space, or have too many files.
##  GetCachedUGCCount
int32 GetCachedUGCCount();
  
**Returns:** [int32](https://partner.steamgames.com/doc/api/steam_api#int32)
##  GetCachedUGCHandle
UGCHandle_t GetCachedUGCHandle( int32 iCachedContent );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **iCachedContent**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
  
**Returns:** [UGCHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCHandle_t)
##  GetFileCount
int32 GetFileCount();
Gets the total number of local files synchronized by Steam Cloud.  
  
Used for enumeration with [GetFileNameAndSize](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetFileNameAndSize).  
  
**Returns:** [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  
The number of files present for the current user, including files in subfolders.
##  GetFileNameAndSize
const char * GetFileNameAndSize( int iFile, int32 *pnFileSizeInBytes );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **iFile**  | int  | The index of the file, this should be between 0 and [GetFileCount](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetFileCount).  |  
| **pnFileSizeInBytes**  |  [int32](https://partner.steamgames.com/doc/api/steam_api#int32) *  | Returns the file size in bytes.  |  
  
Gets the file name and size of a file from the index.  
  
**NOTE:** You must call [GetFileCount](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetFileCount) first to get the number of files.  
  
**Returns:** const char *  
The name of the file at the specified index, if it exists. Returns an empty string ("") if the file doesn't exist.  
  
**Example:**  

int32 fileCount = SteamRemoteStorage()->GetFileCount(); for ( int i = 0; i < fileCount; ++i ) { int32 fileSize; const char *fileName = SteamRemoteStorage()->GetFileNameAndSize( i, &fileSize ); // Do something with fileSize and fileName }
##  GetFileSize
int32 GetFileSize( const char *pchFile );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  | The name of the file.  |  
  
Gets the specified files size in bytes.  
  
**Returns:** [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  
The size of the file in bytes. Returns**0** if the file does not exist.
##  GetFileTimestamp
int64 GetFileTimestamp( const char *pchFile );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  | The name of the file.  |  
  
Gets the specified file's last modified timestamp in Unix epoch format (seconds since Jan 1st 1970).  
  
**Returns:** [int64](https://partner.steamgames.com/doc/api/steam_api#int64)  
The last modified timestamp in Unix epoch format (seconds since Jan 1st 1970).
##  GetLocalFileChangeCount
int32 GetLocalFileChangeCount( );
  
Note: only applies to applications flagged as supporting dynamic Steam Cloud sync.  
  
When your application receives a [RemoteStorageLocalFileChange_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageLocalFileChange_t), use this method to get the number of changes (file updates and file deletes) that have been made. You can then iterate the changes using [GetLocalFileChange](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetLocalFileChange).  
  
**Returns:** [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  
The number of local file changes that have occurred.
##  GetLocalFileChange
const char *GetLocalFileChange( int iFile, ERemoteStorageLocalFileChange *pEChangeType, ERemoteStorageFilePathType *pEFilePathType );
  
Note: only applies to applications flagged as supporting dynamic Steam Cloud sync.  
  
After calling [GetLocalFileChangeCount](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetLocalFileChangeCount), use this method to iterate over the changes. The changes described have already been made to local files. Your application should take appropriate action to reload state from disk, and possibly notify the user.   
  
For example: The local system had been suspended, during which time the user played elsewhere and uploaded changes to the Steam Cloud. On resume, Steam downloads those changes to the local system before resuming the application. The application receives an [RemoteStorageLocalFileChange_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageLocalFileChange_t), and uses [GetLocalFileChangeCount](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetLocalFileChangeCount) and [GetLocalFileChange](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetLocalFileChange) to iterate those changes. Depending on the application structure and the nature of the changes, the application could:  
  

  * Re-load game progress to resume at exactly the point where the user was when they exited the game on the other device  

  * Notify the user of any synchronized changes that don't require reloading  

  * etc

  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **iFile**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  | Zero-based index of the change  |  
| **pEChangeType**  | [ERemoteStorageLocalFileChange](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#ERemoteStorageLocalFileChange)  | What happened to this file  |  
| **pEFilePathType**  | [ERemoteStorageFilePathType](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#ERemoteStorageFilePathType)  | Type of path to the file returned  |  
  
**Returns:** const char *  
The file name or full path of the file affected by this change. See comments on `pEFilePathType` above for more detail.
##  GetQuota
bool GetQuota( uint64 *pnTotalBytes, uint64 *puAvailableBytes );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pnTotalBytes**  |  [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64) *  | Returns the total amount of bytes the user has access to.  |  
| **puAvailableBytes**  |  [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64) *  | Returns the number of bytes available.  |  
  
Gets the number of bytes available, and used on the users Steam Cloud storage.  
  
**Returns:** bool  
This function always returns **true**.
##  GetSyncPlatforms
ERemoteStoragePlatform GetSyncPlatforms( const char *pchFile );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  | The name of the file.  |  
  
Obtains the platforms that the specified file will syncronize to.  
  
**Returns:** [ERemoteStoragePlatform](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#ERemoteStoragePlatform)  
Bitfield containing the platforms that the file was set to with [SetSyncPlatforms](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#SetSyncPlatforms).
##  GetUGCDetails
bool GetUGCDetails( UGCHandle_t hContent, AppId_t *pnAppID, char **ppchName, int32 *pnFileSizeInBytes, CSteamID *pSteamIDOwner );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **hContent**  | [UGCHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCHandle_t)  |   |  
| **pnAppID**  |  [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t) *  |   |  
| **ppchName**  | char **  |   |  
| **pnFileSizeInBytes**  |  [int32](https://partner.steamgames.com/doc/api/steam_api#int32) *  |   |  
| **pSteamIDOwner**  |  [CSteamID](https://partner.steamgames.com/doc/api/steam_api#CSteamID) *  |   |  
  
**Returns:** bool
##  GetUGCDownloadProgress
bool GetUGCDownloadProgress( UGCHandle_t hContent, int32 *pnBytesDownloaded, int32 *pnBytesExpected );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **hContent**  | [UGCHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCHandle_t)  |   |  
| **pnBytesDownloaded**  |  [int32](https://partner.steamgames.com/doc/api/steam_api#int32) *  |   |  
| **pnBytesExpected**  |  [int32](https://partner.steamgames.com/doc/api/steam_api#int32) *  |   |  
  
**Returns:** bool
##  IsCloudEnabledForAccount
bool IsCloudEnabledForAccount();
Checks if the account wide Steam Cloud setting is enabled for this user; or if they disabled it in the Settings->Cloud dialog.  
  
Ensure that you are also checking [IsCloudEnabledForApp](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#IsCloudEnabledForApp), as these two options are mutually exclusive.  
  
**Returns:** bool  
**true** if Steam Cloud is enabled for this account; otherwise, **false**.
##  IsCloudEnabledForApp
bool IsCloudEnabledForApp();
Checks if the per game Steam Cloud setting is enabled for this user; or if they disabled it in the Game Properties->Update dialog.  
  
Ensure that you are also checking [IsCloudEnabledForAccount](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#IsCloudEnabledForAccount), as these two options are mutually exclusive.  
  
It's generally recommended that you allow the user to toggle this setting within your in-game options, you can toggle it with [SetCloudEnabledForApp](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#SetCloudEnabledForApp).  
  
**Returns:** bool  
**true** if Steam Cloud is enabled for this app; otherwise, **false**.
##  SetCloudEnabledForApp
void SetCloudEnabledForApp( bool bEnabled );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **bEnabled**  | bool  | Enable (**true**) or disable (**false**) the Steam Cloud for this application?  |  
  
Toggles whether the Steam Cloud is enabled for your application.  
  
This setting can be queried with [IsCloudEnabledForApp](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#IsCloudEnabledForApp).  
  
**NOTE:** This must only ever be called as the direct result of the user explicitly requesting that it's enabled or not. This is typically accomplished with a checkbox within your in-game options.
##  SetSyncPlatforms
bool SetSyncPlatforms( const char *pchFile, ERemoteStoragePlatform eRemoteStoragePlatform );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  | The name of the file.  |  
| **eRemoteStoragePlatform**  | [ERemoteStoragePlatform](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#ERemoteStoragePlatform)  | The platforms that the file will be syncronized to.  |  
  
Allows you to specify which operating systems a file will be synchronized to.  
  
Use this if you have a multiplatform game but have data which is incompatible between platforms.  
  
Files default to [k_ERemoteStoragePlatformAll](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_ERemoteStoragePlatformAll) when they are first created. You can use the bitwise OR operator, "|" to specify multiple platforms.  
  
**Returns:** bool  
**true** if the file exists, otherwise false.
##  UGCDownload
SteamAPICall_t UGCDownload( UGCHandle_t hContent, uint32 unPriority );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **hContent**  | [UGCHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCHandle_t)  |   |  
| **unPriority**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  |   |  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageDownloadUGCResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageDownloadUGCResult_t) call result.
##  UGCDownloadToLocation
SteamAPICall_t UGCDownloadToLocation( UGCHandle_t hContent, const char *pchLocation, uint32 unPriority );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **hContent**  | [UGCHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCHandle_t)  |   |  
| **pchLocation**  | const char *  |   |  
| **unPriority**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  |   |  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageDownloadUGCResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageDownloadUGCResult_t) call result.
##  UGCRead
int32 UGCRead( UGCHandle_t hContent, void *pvData, int32 cubDataToRead, uint32 cOffset, EUGCReadAction eAction );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **hContent**  | [UGCHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCHandle_t)  |   |  
| **pvData**  | void *  |   |  
| **cubDataToRead**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **cOffset**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  |   |  
| **eAction**  | [EUGCReadAction](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EUGCReadAction)  |   |  
  
**Returns:** [int32](https://partner.steamgames.com/doc/api/steam_api#int32)
##  Callbacks
These are callbacks which can be fired by calling [SteamAPI_RunCallbacks](https://partner.steamgames.com/doc/api/steam_api#SteamAPI_RunCallbacks). Many of these will be fired directly in response to the member functions of `ISteamRemoteStorage`.
##  RemoteStorageDownloadUGCResult_t
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_hFile**  | [UGCHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCHandle_t)  | The handle to the file that was attempted to be downloaded.  |  
| **m_nAppID**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  | ID of the app that created this file.  |  
| **m_nSizeInBytes**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  | The size of the file that was downloaded, in bytes.  |  
| **m_pchFileName**  | char［[k_cchFilenameMax](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_cchFilenameMax)］  | The name of the file that was downloaded.  |  
| **m_ulSteamIDOwner**  | [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64)  | Steam ID of the user who created this content.  |  
  
**Associated Functions:** [UGCDownload](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCDownload), [UGCDownloadToLocation](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCDownloadToLocation)
##  RemoteStorageFileReadAsyncComplete_t
Response when reading a file asyncrounously with [FileReadAsync](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileReadAsync).  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_hFileReadAsync**  | [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t)  | Call handle of the async read which was made, must be passed to [FileReadAsyncComplete](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileReadAsyncComplete) to get the data.  |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  
If the local read was successful this will be [k_EResultOK](https://partner.steamgames.com/doc/api/steam_api#k_EResultOK), you can then call [FileReadAsyncComplete](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileReadAsyncComplete) to get the data.  |  
| **m_nOffset**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | Offset into the file this read was at.  |  
| **m_cubRead**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | Amount of bytes read - will be the <= the amount requested.  |  
  
**Associated Functions:** [FileReadAsync](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileReadAsync)
##  RemoteStorageFileShareResult_t
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation  |  
| **m_hFile**  | [UGCHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCHandle_t)  | The handle that can be shared with users and features  |  
| **m_rgchFilename**  | char［[k_cchFilenameMax](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_cchFilenameMax)］  | The name of the file that was shared  |  
  
**Associated Functions:** [FileShare](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileShare)
##  RemoteStorageFileWriteAsyncComplete_t
Response when writing a file asyncrounously with [FileWriteAsync](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileWriteAsync).  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  
If the local write was successful then this will be [k_EResultOK](https://partner.steamgames.com/doc/api/steam_api#k_EResultOK) - any other value likely indicates that the filename is invalid or the available quota would have been exceeded by the requested write. Any attempt to write files that exceed this size will return an EResult of [k_EResultInvalidParam](https://partner.steamgames.com/doc/api/steam_api#k_EResultInvalidParam). Writing files to the cloud is limited to 100MiB.  |  
  
**Associated Functions:** [FileWriteAsync](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileWriteAsync)
##  RemoteStorageLocalFileChange_t
If a Steam app is flagged for supporting dynamic Steam Cloud sync, and a sync occurs, this callback will be posted to the app if any local files changed.  
  
**Associated Functions:** [GetLocalFileChangeCount](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetLocalFileChangeCount), [GetLocalFileChange](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetLocalFileChange)
##  RemoteStoragePublishedFileSubscribed_t
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_nPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  | The published file id  |  
| **m_nAppID**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  | ID of the app that will consume this file.  |  
##  RemoteStoragePublishedFileUnsubscribed_t
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_nPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  | The published file id  |  
| **m_nAppID**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  | ID of the app that will consume this file.  |  
##  RemoteStorageSubscribePublishedFileResult_t
Called when the user has subscribed to a piece of UGC. Result from [ISteamUGC::SubscribeItem](https://partner.steamgames.com/doc/api/ISteamUGC#SubscribeItem).  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_nPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  | The workshop item that the user subscribed to.  |  
  
**Associated Functions:** [SubscribePublishedFile](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#SubscribePublishedFile)
##  RemoteStorageUnsubscribePublishedFileResult_t
Called when the user has unsubscribed from a piece of UGC. Result from [ISteamUGC::UnsubscribeItem](https://partner.steamgames.com/doc/api/ISteamUGC#UnsubscribeItem).  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_nPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  | The workshop item that the user unsubscribed from.  |  
  
**Associated Functions:** [UnsubscribePublishedFile](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UnsubscribePublishedFile)
##  Structs
These are structs which functions in ISteamRemoteStorage may return and/or interact with.
##  SteamParamStringArray_t
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_ppStrings**  | const char **  | Array of strings.  |  
| **m_nNumStrings**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  | The number of strings that are in [param]m_ppStrings[/param].  |  
##  Enums
These are enums which are defined for use with ISteamRemoteStorage.
##  ERemoteStorageLocalFileChange
Ways in which a local file may be changed by Steam during the application session. See [GetLocalFileChange](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetLocalFileChange).  
  
  
| Name  | Value  | Description  |  
| --- | --- | --- |  
| **k_ERemoteStorageLocalFileChange_Invalid**  | 0  | Unused.  |  
| **k_ERemoteStorageLocalFileChange_FileUpdated**  | 1  | The file contents changed.  |  
| **k_ERemoteStorageLocalFileChange_FileDeleted**  | 2  | The file was deleted.  |  
##  ERemoteStorageFilePathType
For APIs that may return file paths in different forms. See [GetLocalFileChange](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetLocalFileChange).  
  
  
| Name  | Value  | Description  |  
| --- | --- | --- |  
| **k_ERemoteStorageFilePathType_Invalid**  | 0  | Unused.  |  
| **k_ERemoteStorageFilePathType_Absolute**  | 1  | An absolute disk path is provided. This type of path is used for files managed via AutoCloud.  |  
| **k_ERemoteStorageFilePathType_APIFilename**  | 2  | An ISteamRemoteStorage API relative path is provided. This type of path is used for files managed via the ISteamRemoteStorage API methods (FileWrite, FileRead, etc).  |  
##  ERemoteStoragePlatform
Sync Platforms flags. These can be used with [SetSyncPlatforms](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#SetSyncPlatforms) to restrict a file to a specific OS.  
  
  
| Name  | Value  | Description  |  
| --- | --- | --- |  
| **k_ERemoteStoragePlatformNone**  | 0  | This file will not be downloaded on any platform.  |  
| **k_ERemoteStoragePlatformWindows**  | (1 << 0)  | This file will download on Windows.  |  
| **k_ERemoteStoragePlatformOSX**  | (1 << 1)  | This file will download on macOS.  |  
| **k_ERemoteStoragePlatformPS3**  | (1 << 2)  | This file will download on the Playstation 3.  |  
| **k_ERemoteStoragePlatformLinux**  | (1 << 3)  | This file will download on SteamOS/Linux.  |  
| **k_ERemoteStoragePlatformReserved2**  | (1 << 4)  | Reserved.  |  
| **k_ERemoteStoragePlatformAll**  | 0xffffffff  | This file will download on every platform. This is the default.  |  
##  ERemoteStoragePublishedFileVisibility
Possible visibility states that a Workshop item can be in.  
  
  
| Name  | Value  | Description  |  
| --- | --- | --- |  
| **k_ERemoteStoragePublishedFileVisibilityPublic**  | 0  | Visible to everyone.  |  
| **k_ERemoteStoragePublishedFileVisibilityFriendsOnly**  | 1  | Visible to friends only.  |  
| **k_ERemoteStoragePublishedFileVisibilityPrivate**  | 2  | Only visible to the creator. Setting an item to private is the closest that you can get to deleting a workshop item from the API.  |  
| **k_ERemoteStoragePublishedFileVisibilityUnlisted**  | 3  | Visible to everyone, but will not be returned in any global queries.   
Will also not be returned in any user lists unless the caller is the creator or a subscriber.  |  
##  EUGCReadAction
Possible UGC Read Actions used with [UGCRead](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCRead).  
  
  
| Name  | Value  | Description  |  
| --- | --- | --- |  
| **k_EUGCRead_ContinueReadingUntilFinished**  | 0  | Keeps the file handle open unless the last byte is read. You can use this when reading large files (over 100MB) in sequential chunks.  
If the last byte is read, this will behave the same as k_EUGCRead_Close. Otherwise, it behaves the same as k_EUGCRead_ContinueReading.  
This value maintains the same behavior as before the EUGCReadAction parameter was introduced.  |  
| **k_EUGCRead_ContinueReading**  | 1  | Keeps the file handle open. Use this when using UGCRead to seek to different parts of the file.  
When you are done seeking around the file, make a final call with k_EUGCRead_Close to close it.  |  
| **k_EUGCRead_Close**  | 2  | Frees the file handle. Use this when you're done reading the content.  
To read the file from Steam again you will need to call UGCDownload again.  |  
##  EWorkshopEnumerationType
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Value  | Description  |  
| --- | --- | --- |  
| **k_EWorkshopEnumerationTypeRankedByVote**  | 0  |   |  
| **k_EWorkshopEnumerationTypeRecent**  | 1  |   |  
| **k_EWorkshopEnumerationTypeTrending**  | 2  |   |  
| **k_EWorkshopEnumerationTypeFavoritesOfFriends**  | 3  |   |  
| **k_EWorkshopEnumerationTypeVotedByFriends**  | 4  |   |  
| **k_EWorkshopEnumerationTypeContentByFriends**  | 5  |   |  
| **k_EWorkshopEnumerationTypeRecentFromFollowedUsers**  | 6  |   |  
##  EWorkshopFileAction
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Value  | Description  |  
| --- | --- | --- |  
| **k_EWorkshopFileActionPlayed**  | 0  | The user has played with or on this item. (e.g. Loaded a weapon or level.)  |  
| **k_EWorkshopFileActionCompleted**  | 1  | The user has completed this item. (e.g. Got to the end of a linear map.)  |  
##  EWorkshopFileType
The way that a shared file will be shared with the community.  
  
  
| Name  | Value  | Description  |  
| --- | --- | --- |  
| **k_EWorkshopFileTypeFirst**  | 0  | Only used for enumerating.  |  
| **k_EWorkshopFileTypeCommunity**  | 0  | Normal Workshop item that can be subscribed to.  |  
| **k_EWorkshopFileTypeMicrotransaction**  | 1  | Workshop item that is meant to be voted on for the purpose of selling in-game. (See: [Curated Workshop](https://partner.steamgames.com/doc/features/workshop#curated_workshop))  |  
| **k_EWorkshopFileTypeCollection**  | 2  | A collection of Workshop items.  |  
| **k_EWorkshopFileTypeArt**  | 3  | Artwork.  |  
| **k_EWorkshopFileTypeVideo**  | 4  | External video.  |  
| **k_EWorkshopFileTypeScreenshot**  | 5  | Screenshot.  |  
| **k_EWorkshopFileTypeGame**  | 6  | Unused, used to be for Greenlight game entries  |  
| **k_EWorkshopFileTypeSoftware**  | 7  | Unused, used to be for Greenlight software entries.  |  
| **k_EWorkshopFileTypeConcept**  | 8  | Unused, used to be for Greenlight concepts.  |  
| **k_EWorkshopFileTypeWebGuide**  | 9  | Steam web guide.  |  
| **k_EWorkshopFileTypeIntegratedGuide**  | 10  | Application integrated guide.  |  
| **k_EWorkshopFileTypeMerch**  | 11  | Workshop merchandise meant to be voted on for the purpose of being sold.  |  
| **k_EWorkshopFileTypeControllerBinding**  | 12  | Steam Controller bindings.  |  
| **k_EWorkshopFileTypeSteamworksAccessInvite**  | 13  | Only used internally in Steam.  |  
| **k_EWorkshopFileTypeSteamVideo**  | 14  | Steam video.  |  
| **k_EWorkshopFileTypeGameManagedItem**  | 15  | Managed completely by the game, not the user, and not shown on the web.  |  
| **k_EWorkshopFileTypeMax**  | 16  | Only used for enumerating.  |  
##  EWorkshopVideoProvider
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Value  | Description  |  
| --- | --- | --- |  
| **k_EWorkshopVideoProviderNone**  | 0  | The item has no video.  |  
| **k_EWorkshopVideoProviderYoutube**  | 1  | The item has a Youtube video.  |  
##  EWorkshopVote
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Value  | Description  |  
| --- | --- | --- |  
| **k_EWorkshopVoteUnvoted**  | 0  | The user has not voted.  |  
| **k_EWorkshopVoteFor**  | 1  | The user has voted this item up.  |  
| **k_EWorkshopVoteAgainst**  | 2  | The user has voted this item down.  |  
| **k_EWorkshopVoteLater**  | 3  | The user has chosen to vote later.  |  
##  Typedefs
These are typedefs which are defined for use with ISteamRemoteStorage.  
  
  
| Name  | Base type  | Description  |  
| --- | --- | --- |  
| **PublishedFileId_t**  | [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64)  | A unique handle to an individual workshop item.  |  
| **PublishedFileUpdateHandle_t**  | [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64)  | Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  |  
| **UGCFileWriteStreamHandle_t**  | [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64)  | Handle used when asynchronously writing to Steam Cloud.  |  
| **UGCHandle_t**  | [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64)  | A unique handle to a piece of user generated content.  |  
##  Constants
These are constants which are defined for use with ISteamRemoteStorage.  
  
  
| Name  | Type  | Value  | Description  |  
| --- | --- | --- | --- |  
| **k_cchFilenameMax**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | 260  | The maximum length that a Steam Cloud file path can be.  |  
| **k_cchPublishedDocumentChangeDescriptionMax**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | 8000  | Unused.  |  
| **k_cchPublishedDocumentDescriptionMax**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | 8000  | The maximum size in bytes that a Workshop item description can be.  |  
| **k_cchPublishedDocumentTitleMax**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | 128 + 1  | The maximum size in bytes that a Workshop item title can be.  |  
| **k_cchPublishedFileURLMax**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | 256  | The maximum size in bytes that a Workshop item URL can be.  |  
| **k_cchTagListMax**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | 1024 + 1  | The maximum size in bytes that a Workshop item comma separated tag list can be.  |  
| **k_PublishedFileIdInvalid**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  | 0  | An invalid Workshop item handle.  |  
| **k_PublishedFileUpdateHandleInvalid**  | [PublishedFileUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileUpdateHandle_t)  | 0xffffffffffffffffull  | Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  |  
| **k_UGCFileStreamHandleInvalid**  | [UGCFileWriteStreamHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCFileWriteStreamHandle_t)  | 0xffffffffffffffffull  | Returned when an error has occured when using [FileWriteStreamOpen](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#FileWriteStreamOpen).  |  
| **k_UGCHandleInvalid**  | [UGCHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCHandle_t)  | 0xffffffffffffffffull  | An invalid UGC Handle. This is often returned by functions signifying an error.  |  
| **k_unEnumeratePublishedFilesMaxResults**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | 50  | Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  |  
| **k_unMaxCloudFileChunkSize**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | 100 * 1024 * 1024  | Defines the largest allowed file size for the Steam Cloud.  
Cloud files cannot be written in a single chunk over 100MiB and cannot be over 200MiB total.  |  
| **STEAMREMOTESTORAGE_INTERFACE_VERSION**  | const char *  | "STEAMREMOTESTORAGE_INTERFACE_VERSION014"  |   |  
##  Deprecated Member Functions
Deprecated functions - these have often been replaced by functions from newer API interfaces.
##  CommitPublishedFileUpdate
SteamAPICall_t CommitPublishedFileUpdate( PublishedFileUpdateHandle_t updateHandle );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **updateHandle**  | [PublishedFileUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileUpdateHandle_t)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageUpdatePublishedFileResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageUpdatePublishedFileResult_t) call result.
##  CreatePublishedFileUpdateRequest
PublishedFileUpdateHandle_t CreatePublishedFileUpdateRequest( PublishedFileId_t unPublishedFileId );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [PublishedFileUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileUpdateHandle_t)
##  DeletePublishedFile
SteamAPICall_t DeletePublishedFile( PublishedFileId_t unPublishedFileId );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.
##  EnumeratePublishedFilesByUserAction
SteamAPICall_t EnumeratePublishedFilesByUserAction( EWorkshopFileAction eAction, uint32 unStartIndex );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **eAction**  | [EWorkshopFileAction](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EWorkshopFileAction)  |   |  
| **unStartIndex**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageEnumeratePublishedFilesByUserActionResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageEnumeratePublishedFilesByUserActionResult_t) call result.
##  EnumeratePublishedWorkshopFiles
SteamAPICall_t EnumeratePublishedWorkshopFiles( EWorkshopEnumerationType eEnumerationType, uint32 unStartIndex, uint32 unCount, uint32 unDays, SteamParamStringArray_t *pTags, SteamParamStringArray_t *pUserTags );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **eEnumerationType**  | [EWorkshopEnumerationType](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EWorkshopEnumerationType)  |   |  
| **unStartIndex**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  |   |  
| **unCount**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  |   |  
| **unDays**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  |   |  
| **pTags**  |  [SteamParamStringArray_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#SteamParamStringArray_t) *  |   |  
| **pUserTags**  |  [SteamParamStringArray_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#SteamParamStringArray_t) *  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageEnumerateWorkshopFilesResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageEnumerateWorkshopFilesResult_t) call result.
##  EnumerateUserPublishedFiles
SteamAPICall_t EnumerateUserPublishedFiles( uint32 unStartIndex );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unStartIndex**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageEnumerateUserPublishedFilesResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageEnumerateUserPublishedFilesResult_t) call result.
##  EnumerateUserSharedWorkshopFiles
SteamAPICall_t EnumerateUserSharedWorkshopFiles( CSteamID steamId, uint32 unStartIndex, SteamParamStringArray_t *pRequiredTags, SteamParamStringArray_t *pExcludedTags );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **steamId**  | [CSteamID](https://partner.steamgames.com/doc/api/steam_api#CSteamID)  |   |  
| **unStartIndex**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  |   |  
| **pRequiredTags**  |  [SteamParamStringArray_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#SteamParamStringArray_t) *  |   |  
| **pExcludedTags**  |  [SteamParamStringArray_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#SteamParamStringArray_t) *  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageEnumerateUserPublishedFilesResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageEnumerateUserPublishedFilesResult_t) call result.
##  EnumerateUserSubscribedFiles
SteamAPICall_t EnumerateUserSubscribedFiles( uint32 unStartIndex );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unStartIndex**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageEnumerateUserSubscribedFilesResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageEnumerateUserSubscribedFilesResult_t) call result.
##  GetPublishedFileDetails
SteamAPICall_t GetPublishedFileDetails( PublishedFileId_t unPublishedFileId, uint32 unMaxSecondsOld );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
| **unMaxSecondsOld**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageGetPublishedFileDetailsResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageGetPublishedFileDetailsResult_t) call result.
##  GetPublishedItemVoteDetails
SteamAPICall_t GetPublishedItemVoteDetails( PublishedFileId_t unPublishedFileId );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageGetPublishedItemVoteDetailsResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageGetPublishedItemVoteDetailsResult_t) call result.
##  GetUserPublishedItemVoteDetails
SteamAPICall_t GetUserPublishedItemVoteDetails( PublishedFileId_t unPublishedFileId );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageGetPublishedItemVoteDetailsResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageGetPublishedItemVoteDetailsResult_t) call result.
##  PublishVideo
SteamAPICall_t PublishVideo( EWorkshopVideoProvider eVideoProvider, const char *pchVideoAccount, const char *pchVideoIdentifier, const char *pchPreviewFile, AppId_t nConsumerAppId, const char *pchTitle, const char *pchDescription, ERemoteStoragePublishedFileVisibility eVisibility, SteamParamStringArray_t *pTags );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **eVideoProvider**  | [EWorkshopVideoProvider](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EWorkshopVideoProvider)  |   |  
| **pchVideoAccount**  | const char *  |   |  
| **pchVideoIdentifier**  | const char *  |   |  
| **pchPreviewFile**  | const char *  |   |  
| **nConsumerAppId**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  |   |  
| **pchTitle**  | const char *  |   |  
| **pchDescription**  | const char *  |   |  
| **eVisibility**  | [ERemoteStoragePublishedFileVisibility](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#ERemoteStoragePublishedFileVisibility)  |   |  
| **pTags**  |  [SteamParamStringArray_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#SteamParamStringArray_t) *  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStoragePublishFileProgress_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStoragePublishFileProgress_t) call result.
##  PublishWorkshopFile
SteamAPICall_t PublishWorkshopFile( const char *pchFile, const char *pchPreviewFile, AppId_t nConsumerAppId, const char *pchTitle, const char *pchDescription, ERemoteStoragePublishedFileVisibility eVisibility, SteamParamStringArray_t *pTags, EWorkshopFileType eWorkshopFileType );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pchFile**  | const char *  |   |  
| **pchPreviewFile**  | const char *  |   |  
| **nConsumerAppId**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  |   |  
| **pchTitle**  | const char *  |   |  
| **pchDescription**  | const char *  |   |  
| **eVisibility**  | [ERemoteStoragePublishedFileVisibility](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#ERemoteStoragePublishedFileVisibility)  |   |  
| **pTags**  |  [SteamParamStringArray_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#SteamParamStringArray_t) *  |   |  
| **eWorkshopFileType**  | [EWorkshopFileType](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EWorkshopFileType)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStoragePublishFileProgress_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStoragePublishFileProgress_t) call result.
##  SetUserPublishedFileAction
SteamAPICall_t SetUserPublishedFileAction( PublishedFileId_t unPublishedFileId, EWorkshopFileAction eAction );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
| **eAction**  | [EWorkshopFileAction](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EWorkshopFileAction)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageSetUserPublishedFileActionResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageSetUserPublishedFileActionResult_t) call result.
##  SubscribePublishedFile
SteamAPICall_t SubscribePublishedFile( PublishedFileId_t unPublishedFileId );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageSubscribePublishedFileResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageSubscribePublishedFileResult_t) call result.
##  UnsubscribePublishedFile
SteamAPICall_t UnsubscribePublishedFile( PublishedFileId_t unPublishedFileId );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageUnsubscribePublishedFileResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageUnsubscribePublishedFileResult_t) call result.
##  UpdatePublishedFileDescription
bool UpdatePublishedFileDescription( PublishedFileUpdateHandle_t updateHandle, const char *pchDescription );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **updateHandle**  | [PublishedFileUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileUpdateHandle_t)  |   |  
| **pchDescription**  | const char *  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** bool
##  UpdatePublishedFileFile
bool UpdatePublishedFileFile( PublishedFileUpdateHandle_t updateHandle, const char *pchFile );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **updateHandle**  | [PublishedFileUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileUpdateHandle_t)  |   |  
| **pchFile**  | const char *  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** bool
##  UpdatePublishedFilePreviewFile
bool UpdatePublishedFilePreviewFile( PublishedFileUpdateHandle_t updateHandle, const char *pchPreviewFile );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **updateHandle**  | [PublishedFileUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileUpdateHandle_t)  |   |  
| **pchPreviewFile**  | const char *  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** bool
##  UpdatePublishedFileSetChangeDescription
bool UpdatePublishedFileSetChangeDescription( PublishedFileUpdateHandle_t updateHandle, const char *pchChangeDescription );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **updateHandle**  | [PublishedFileUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileUpdateHandle_t)  |   |  
| **pchChangeDescription**  | const char *  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** bool
##  UpdatePublishedFileTags
bool UpdatePublishedFileTags( PublishedFileUpdateHandle_t updateHandle, SteamParamStringArray_t *pTags );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **updateHandle**  | [PublishedFileUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileUpdateHandle_t)  |   |  
| **pTags**  |  [SteamParamStringArray_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#SteamParamStringArray_t) *  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** bool
##  UpdatePublishedFileTitle
bool UpdatePublishedFileTitle( PublishedFileUpdateHandle_t updateHandle, const char *pchTitle );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **updateHandle**  | [PublishedFileUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileUpdateHandle_t)  |   |  
| **pchTitle**  | const char *  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** bool
##  UpdatePublishedFileVisibility
bool UpdatePublishedFileVisibility( PublishedFileUpdateHandle_t updateHandle, ERemoteStoragePublishedFileVisibility eVisibility );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **updateHandle**  | [PublishedFileUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileUpdateHandle_t)  |   |  
| **eVisibility**  | [ERemoteStoragePublishedFileVisibility](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#ERemoteStoragePublishedFileVisibility)  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** bool
##  UpdateUserPublishedItemVote
SteamAPICall_t UpdateUserPublishedItemVote( PublishedFileId_t unPublishedFileId, bool bVoteUp );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **unPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
| **bVoteUp**  | bool  |   |  
  
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [RemoteStorageUpdateUserPublishedItemVoteResult_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#RemoteStorageUpdateUserPublishedItemVoteResult_t) call result.
##  Deprecated Callbacks
Callbacks associated with deprecated member functions
##  RemoteStorageDeletePublishedFileResult_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_nPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
  
**Associated Functions:** [DeletePublishedFile](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#DeletePublishedFile)
##  RemoteStorageEnumeratePublishedFilesByUserActionResult_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_eAction**  | [EWorkshopFileAction](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EWorkshopFileAction)  | the action that was filtered on  |  
| **m_nResultsReturned**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **m_nTotalResultCount**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **m_rgPublishedFileId**  |  [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)［[k_unEnumeratePublishedFilesMaxResults](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_unEnumeratePublishedFilesMaxResults)］  |   |  
| **m_rgRTimeUpdated**  |  [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)［[k_unEnumeratePublishedFilesMaxResults](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_unEnumeratePublishedFilesMaxResults)］  |   |  
  
**Associated Functions:** [EnumeratePublishedFilesByUserAction](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EnumeratePublishedFilesByUserAction)
##  RemoteStorageEnumerateUserPublishedFilesResult_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_nResultsReturned**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **m_nTotalResultCount**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **m_rgPublishedFileId**  |  [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)［[k_unEnumeratePublishedFilesMaxResults](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_unEnumeratePublishedFilesMaxResults)］  |   |  
  
**Associated Functions:** [EnumerateUserPublishedFiles](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EnumerateUserPublishedFiles), [EnumerateUserSharedWorkshopFiles](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EnumerateUserSharedWorkshopFiles)
##  RemoteStorageEnumerateUserSharedWorkshopFilesResult_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_nResultsReturned**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **m_nTotalResultCount**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **m_rgPublishedFileId**  |  [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)［[k_unEnumeratePublishedFilesMaxResults](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_unEnumeratePublishedFilesMaxResults)］  |   |  
##  RemoteStorageEnumerateUserSubscribedFilesResult_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_nResultsReturned**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **m_nTotalResultCount**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **m_rgPublishedFileId**  |  [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)［[k_unEnumeratePublishedFilesMaxResults](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_unEnumeratePublishedFilesMaxResults)］  |   |  
| **m_rgRTimeSubscribed**  |  [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)［[k_unEnumeratePublishedFilesMaxResults](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_unEnumeratePublishedFilesMaxResults)］  |   |  
  
**Associated Functions:** [EnumerateUserSubscribedFiles](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EnumerateUserSubscribedFiles)
##  RemoteStorageEnumerateWorkshopFilesResult_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  |   |  
| **m_nResultsReturned**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **m_nTotalResultCount**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **m_rgPublishedFileId**  |  [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)［[k_unEnumeratePublishedFilesMaxResults](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_unEnumeratePublishedFilesMaxResults)］  |   |  
| **m_rgScore**  | float［[k_unEnumeratePublishedFilesMaxResults](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_unEnumeratePublishedFilesMaxResults)］  |   |  
| **m_nAppId**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  |   |  
| **m_unStartIndex**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  |   |  
  
**Associated Functions:** [EnumeratePublishedWorkshopFiles](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EnumeratePublishedWorkshopFiles)
##  RemoteStorageGetPublishedFileDetailsResult_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_nPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
| **m_nCreatorAppID**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  | ID of the app that created this file.  |  
| **m_nConsumerAppID**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  | ID of the app that will consume this file.  |  
| **m_rgchTitle**  | char［[k_cchPublishedDocumentTitleMax](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_cchPublishedDocumentTitleMax)］  | title of document  |  
| **m_rgchDescription**  | char［[k_cchPublishedDocumentDescriptionMax](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_cchPublishedDocumentDescriptionMax)］  | description of document  |  
| **m_hFile**  | [UGCHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCHandle_t)  | The handle of the primary file  |  
| **m_hPreviewFile**  | [UGCHandle_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UGCHandle_t)  | The handle of the preview file  |  
| **m_ulSteamIDOwner**  | [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64)  | Steam ID of the user who created this content.  |  
| **m_rtimeCreated**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | time when the published file was created  |  
| **m_rtimeUpdated**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | time when the published file was last updated  |  
| **m_eVisibility**  | [ERemoteStoragePublishedFileVisibility](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#ERemoteStoragePublishedFileVisibility)  |   |  
| **m_bBanned**  | bool  |   |  
| **m_rgchTags**  | char［[k_cchTagListMax](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_cchTagListMax)］  | comma separated list of all tags associated with this file  |  
| **m_bTagsTruncated**  | bool  | whether the list of tags was too long to be returned in the provided buffer  |  
| **m_pchFileName**  | char［[k_cchFilenameMax](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_cchFilenameMax)］  | The name of the primary file  |  
| **m_nFileSize**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  | Size of the primary file  |  
| **m_nPreviewFileSize**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  | Size of the preview file  |  
| **m_rgchURL**  | char［[k_cchPublishedFileURLMax](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#k_cchPublishedFileURLMax)］  | URL (for a video or a website)  |  
| **m_eFileType**  | [EWorkshopFileType](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EWorkshopFileType)  | Type of the file  |  
| **m_bAcceptedForUse**  | bool  | developer has specifically flagged this item as accepted in the Workshop  |  
  
**Associated Functions:** [GetPublishedFileDetails](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetPublishedFileDetails)
##  RemoteStorageGetPublishedItemVoteDetailsResult_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  |   |  
| **m_unPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
| **m_nVotesFor**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **m_nVotesAgainst**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **m_nReports**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  |   |  
| **m_fScore**  | float  |   |  
  
**Associated Functions:** [GetPublishedItemVoteDetails](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetPublishedItemVoteDetails), [GetUserPublishedItemVoteDetails](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#GetUserPublishedItemVoteDetails)
##  RemoteStoragePublishedFileDeleted_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_nPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  | The published file id  |  
| **m_nAppID**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  | ID of the app that will consume this file.  |  
##  RemoteStoragePublishedFileUpdated_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_nPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  | The published file id  |  
| **m_nAppID**  | [AppId_t](https://partner.steamgames.com/doc/api/steam_api#AppId_t)  | ID of the app that will consume this file.  |  
| **m_ulUnused**  | [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64)  | not used anymore  |  
##  RemoteStoragePublishFileProgress_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_dPercentFile**  | double  |   |  
| **m_bPreview**  | bool  |   |  
  
**Associated Functions:** [PublishWorkshopFile](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishWorkshopFile), [PublishVideo](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishVideo)
##  RemoteStoragePublishFileResult_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_nPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
| **m_bUserNeedsToAcceptWorkshopLegalAgreement**  | bool  |   |  
##  RemoteStorageSetUserPublishedFileActionResult_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_nPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  | The published file id  |  
| **m_eAction**  | [EWorkshopFileAction](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EWorkshopFileAction)  | the action that was attempted  |  
  
**Associated Functions:** [SetUserPublishedFileAction](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#SetUserPublishedFileAction)
##  RemoteStorageUpdatePublishedFileResult_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_nPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  |   |  
| **m_bUserNeedsToAcceptWorkshopLegalAgreement**  | bool  |   |  
  
**Associated Functions:** [CommitPublishedFileUpdate](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#CommitPublishedFileUpdate)
##  RemoteStorageUpdateUserPublishedItemVoteResult_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_nPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  | The published file id  |  
  
**Associated Functions:** [UpdateUserPublishedItemVote](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#UpdateUserPublishedItemVote)
##  RemoteStorageUserVoteDetails_t
Deprecated - Only used with the deprecated RemoteStorage based Workshop API.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_eResult**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The result of the operation.  |  
| **m_nPublishedFileId**  | [PublishedFileId_t](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#PublishedFileId_t)  | The published file id  |  
| **m_eVote**  | [EWorkshopVote](https://partner.steamgames.com/doc/api/ISteamRemoteStorage#EWorkshopVote)  | what the user voted  |  
  
  
  

