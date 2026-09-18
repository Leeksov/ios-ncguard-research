/*! \file
 *  \brief 모듈의 외보 노출 인터페이스 정의 파일
 */
#ifndef WORKSPACE_NCGUARD_H
#define WORKSPACE_NCGUARD_H

//
// Rename macro
//
#define exported_initialize         ctor_0
#define exported_addData            ctor_1
#define exported_receivedHandler    ctor_2
#define exported_addGameInteraction ctor_3
#define exported_getInterface       ctor_4

typedef unsigned int(__cdecl* SendHandlerCallback)(const unsigned char* data, unsigned int size);
typedef unsigned int(__cdecl* PluginPolicyHandlerCallback)(unsigned int type, const unsigned char* data, unsigned int size);

typedef unsigned int (__cdecl* DummyPtr)(const void* const);
typedef unsigned int (__cdecl* DecompressZRFilePtr)(const void* const, const unsigned int, void**, unsigned int*);
typedef unsigned int (__cdecl* ReleaseZRFilePtr)(const void* const);
typedef unsigned int (__cdecl* SetPluginPolicyHandlerPtr)(PluginPolicyHandlerCallback);

typedef struct _IOSWRAPPER_INTERFACE {
    DummyPtr dummyPtr0;
    DummyPtr dummyPtr1;
    DummyPtr dummyPtr2;
    DummyPtr dummyPtr3;
    DecompressZRFilePtr decompressZRFile;
    ReleaseZRFilePtr releaseZRFile;
    SetPluginPolicyHandlerPtr setPluginPolicyHandler;
    
} IOSWRAPPER_INTERFACE;

#ifdef __cplusplus
extern "C" {
#endif
  
bool __attribute__((visibility("default"))) exported_initialize(const char* publisherCode, SendHandlerCallback sendHandler);
void __attribute__((visibility("default"))) exported_addData(const char* name, const char* value);
unsigned int __attribute__((visibility("default"))) exported_receivedHandler(const unsigned char* data, unsigned int size);
unsigned int __attribute__((visibility("default"))) exported_addGameInteraction(const unsigned char* data, unsigned int size);
void* __attribute__((visibility("default"))) exported_getInterface();

#ifdef __cplusplus
}
#endif

#endif  // WORKSPACE_NCGUARD_H
