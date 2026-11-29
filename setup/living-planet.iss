; This is the Inno Setup source script for developers, not the installer executable.
; End users launch SETUPGAME.exe for the current Windows release.
#pragma code_page = 65001
#define AppVersion "8.5.4"
#define AppName "Living Planet"

[Setup]
AppId={{2E7A9BB6-4C72-48FC-AD3A-801B5D33A801}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=TPECKA180 (ТРЕСКА180)
DefaultDirName={localappdata}\Programs\Living Planet
DisableDirPage=no
DefaultGroupName={#AppName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
UninstallDisplayIcon={app}\LivingPlanet.exe
SetupIconFile=..\docs\assets\living-planet.ico
OutputDir=..\dist\installer
OutputBaseFilename=SETUPGAME
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64compatible
CloseApplications=yes
RestartApplications=no
Uninstallable=yes

[Tasks]
Name: "desktopicon"; Description: "{cm:DesktopTask}"; GroupDescription: "{cm:ShortcutGroup}"; Flags: unchecked

[Languages]
Name: "ru"; MessagesFile: "compiler:Languages\Russian.isl"
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "es"; MessagesFile: "compiler:Languages\Spanish.isl"
Name: "zhCN"; MessagesFile: "compiler:Languages\ChineseSimplified.isl"
Name: "ptBR"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"
Name: "de"; MessagesFile: "compiler:Languages\German.isl"
Name: "fr"; MessagesFile: "compiler:Languages\French.isl"
Name: "ja"; MessagesFile: "compiler:Languages\Japanese.isl"
Name: "ko"; MessagesFile: "compiler:Languages\Korean.isl"
Name: "it"; MessagesFile: "compiler:Languages\Italian.isl"

[CustomMessages]
ru.DesktopTask=Создать ярлык на рабочем столе
ru.ShortcutGroup=Ярлыки:
ru.LaunchApp=Запустить Living Planet
en.DesktopTask=Create a desktop shortcut
en.ShortcutGroup=Shortcuts:
en.LaunchApp=Launch Living Planet
es.DesktopTask=Crear un acceso directo en el escritorio
es.ShortcutGroup=Accesos directos:
es.LaunchApp=Iniciar Living Planet
zhCN.DesktopTask=创建桌面快捷方式
zhCN.ShortcutGroup=快捷方式：
zhCN.LaunchApp=启动 Living Planet
ptBR.DesktopTask=Criar um atalho na área de trabalho
ptBR.ShortcutGroup=Atalhos:
ptBR.LaunchApp=Iniciar Living Planet
de.DesktopTask=Desktopverknüpfung erstellen
de.ShortcutGroup=Verknüpfungen:
de.LaunchApp=Living Planet starten
fr.DesktopTask=Créer un raccourci sur le bureau
fr.ShortcutGroup=Raccourcis :
fr.LaunchApp=Lancer Living Planet
ja.DesktopTask=デスクトップにショートカットを作成
ja.ShortcutGroup=ショートカット：
ja.LaunchApp=Living Planet を起動
ko.DesktopTask=바탕 화면 바로 가기 만들기
ko.ShortcutGroup=바로 가기:
ko.LaunchApp=Living Planet 실행
it.DesktopTask=Crea un collegamento sul desktop
it.ShortcutGroup=Collegamenti:
it.LaunchApp=Avvia Living Planet

[Files]
Source: "..\dist\LivingPlanet\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\LivingPlanet.exe"; WorkingDir: "{app}"; IconFilename: "{app}\_internal\assets\living-planet.ico"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\LivingPlanet.exe"; WorkingDir: "{app}"; IconFilename: "{app}\_internal\assets\living-planet.ico"; Tasks: desktopicon

[Run]
Filename: "{app}\LivingPlanet.exe"; Description: "{cm:LaunchApp}"; WorkingDir: "{app}"; Flags: postinstall nowait skipifsilent
