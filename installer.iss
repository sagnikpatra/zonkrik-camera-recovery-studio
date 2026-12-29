[Setup]
AppId=ZONKRIK.CameraRecoveryStudio
AppName=ZONKRIK Camera Recovery Studio
AppVersion=3.1.1
AppPublisher=ZONKRIK
AppPublisherURL=https://github.com/sagnikpatra/zonkrik-camera-recovery-studio
DefaultDirName={localappdata}\Programs\ZONKRIK Camera Recovery Studio
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
DisableProgramGroupPage=yes
DisableDirPage=yes
DisableReadyPage=yes
DisableWelcomePage=no
WizardStyle=modern
OutputDir=work\installer
OutputBaseFilename=ZONKRIK-Camera-Recovery-Studio-Setup-x64
Compression=lzma2/fast
SolidCompression=yes
UninstallDisplayIcon={app}\ZONKRIK Handycam Recovery.exe
CloseApplications=yes
SetupLogging=yes

[Files]
Source: "work\offline\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{userprograms}\ZONKRIK Camera Recovery Studio"; Filename: "{app}\ZONKRIK Handycam Recovery.exe"; WorkingDir: "{app}"; Check: not WizardSilent
Name: "{userdesktop}\ZONKRIK Camera Recovery Studio"; Filename: "{app}\ZONKRIK Handycam Recovery.exe"; WorkingDir: "{app}"; Check: not WizardSilent

[Run]
Filename: "{app}\ZONKRIK Handycam Recovery.exe"; WorkingDir: "{app}"; Description: "Launch ZONKRIK Camera Recovery Studio"; Flags: nowait postinstall skipifsilent
