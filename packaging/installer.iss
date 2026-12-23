; Windows installer, started by build.py. Installs for the current user, so no administrator is needed.
; Courses live in "Video Course Creator" in the user's home folder and are never touched, also not by the uninstaller.
[Setup]
AppId={{6B0C2B0E-5D1B-4B57-9F0B-6E4B0E6A7C21}
AppName=Video Course Creator
AppVersion={#Version}
AppPublisher=SpyMinerX
DefaultDirName={autopf}\Video Course Creator
PrivilegesRequired=lowest
DisableProgramGroupPage=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=..\dist
OutputBaseFilename=VideoCourseCreator-{#Version}-Windows-Setup
SetupIconFile=icon.ico
UninstallDisplayIcon={app}\Video Course Creator.exe
Compression=lzma2/fast
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes
[InstallDelete]
Type: filesandordirs; Name: "{app}\_internal"
Type: filesandordirs; Name: "{app}\bundled"
[Files]
Source: "..\dist\Video Course Creator\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion
[Tasks]
Name: desktopicon; Description: "Create a desktop icon"
[Icons]
Name: "{autoprograms}\Video Course Creator"; Filename: "{app}\Video Course Creator.exe"
Name: "{autodesktop}\Video Course Creator"; Filename: "{app}\Video Course Creator.exe"; Tasks: desktopicon
[Run]
Filename: "{app}\Video Course Creator.exe"; Description: "Start Video Course Creator"; Flags: nowait postinstall skipifsilent
Filename: "{app}\Video Course Creator.exe"; Flags: nowait; Check: Relaunch
[Code]
// The app updates itself with /relaunch=1: wait until it has closed, start the new version afterwards.
function Relaunch: Boolean;
begin
  Result := ExpandConstant('{param:relaunch|0}') = '1';
end;
function InitializeSetup: Boolean;
begin
  if Relaunch then Sleep(4000);
  Result := True;
end;
