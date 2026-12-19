// Fearful Symmetry — Asymmetric Side-Aligned Gallery Plate-Info HUD Lockscreen
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Anchored bottom-left as a museum exhibition plate-info wall placard accented in
// Starry Slate-Blue (#89b4e8) and Brushed Silver (#c8cdd8) on Obsidian Midnight (#0f1117).
// Edit here or with:
//   omarchy-shell lock editDesign my-fearfulsymmetryside
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 2

  readonly property int marginX: Math.round(Math.max(48, width * 0.052))
  readonly property int marginY: Math.round(Math.max(44, height * 0.062))
  readonly property int panelWidth: Math.min(468, Math.round(width * 0.34))

  // Fearful Symmetry — Cool Silver & Slate-Blue Gallery Palette
  readonly property color obsidianMidnight: "#0f1117"
  readonly property color galleryShadow: "#0b0d12"
  readonly property color selectionSlate: "#1f2633"
  readonly property color coolSlate: "#2b313e"
  readonly property color hudPanel: Qt.rgba(15 / 255, 17 / 255, 23 / 255, 0.91)
  readonly property color shadowStrip: Qt.rgba(11 / 255, 13 / 255, 18 / 255, 0.95)
  readonly property color softShadow: Qt.rgba(4 / 255, 5 / 255, 9 / 255, 0.65)
  readonly property color brushedSilver: "#c8cdd8"
  readonly property color moonlitPlatinum: "#e2e7f0"
  readonly property color mutedSlate: "#647084"
  readonly property color slateBlue: "#6e95c9"
  readonly property color starryBlue: "#89b4e8"
  readonly property color coolMist: "#7aa8b8"
  readonly property color brightMist: "#9cc4d4"
  readonly property color duskViolet: "#988bb8"
  readonly property color mutedCrimson: "#c97b84"
  readonly property color nightSage: "#7fa88e"

  readonly property string serifFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["Garamond", "Baskerville Old Face", "Georgia", "Liberation Serif"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "serif"
  }

  readonly property string monoFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["JetBrainsMono Nerd Font", "Adwaita Mono", "Liberation Mono", "DejaVu Sans Mono"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "monospace"
  }

  property bool useImperial: true

  function parseWeatherUnit(jsonText) {
    try {
      var cfg = JSON.parse(jsonText)
      if (cfg && Array.isArray(cfg.plugins)) {
        for (var i = 0; i < cfg.plugins.length; i++) {
          var p = cfg.plugins[i]
          if (p && p.id === "io.github.sirjul1337.lock-explorer" && typeof p.weatherUnit === "string") {
            var pu = p.weatherUnit.toLowerCase()
            if (pu === "metric" || pu === "c") return false
            if (pu === "imperial" || pu === "f") return true
          }
        }
      }
      var layout = cfg && cfg.bar && cfg.bar.layout
      if (layout && typeof layout === "object") {
        var zones = Object.keys(layout)
        for (var z = 0; z < zones.length; z++) {
          var list = layout[zones[z]]
          if (!Array.isArray(list)) continue
          for (var j = 0; j < list.length; j++) {
            var entry = list[j]
            if (entry && entry.id === "omarchy.weather" && typeof entry.unit === "string") {
              var u = entry.unit.toLowerCase()
              if (u === "metric") return false
              if (u === "imperial") return true
            }
          }
        }
      }
    } catch (e) {}
    return true
  }

  CappedFile {
    path: Quickshell.env("HOME") + "/.config/omarchy/shell.json"
    maxBytes: 65536
    onLoaded: lock.useImperial = lock.parseWeatherUnit(text())
  }

  LiveWeather {
    id: weather
    lock: lock
  }

  readonly property string weatherTemp: weather.current
    ? (lock.useImperial ? weather.current.temp_F + "°F" : weather.current.temp_C + "°C")
    : ""
  readonly property string weatherDisplay: weatherTemp.length > 0
    ? (weather.condition.length > 0 ? weatherTemp + "  •  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Crisp Fearful Symmetry gallery wallpaper backdrop
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.03
    dim: 0.10
    contrast: 0.03
    vignette: true
    vignetteTop: 0.16
    vignetteMiddle: 0.0
    vignetteBottom: 0.28
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Top-Left Exhibition Gallery Status Placard
  Rectangle {
    anchors.left: parent.left
    anchors.top: parent.top
    anchors.leftMargin: lock.marginX
    anchors.topMargin: Math.round(lock.marginY * 0.78)
    opacity: lock.snapshotMode ? 0 : 1
    width: topBadgeRow.implicitWidth + 30
    height: 32
    radius: 2
    color: lock.hudPanel
    border.width: 1
    border.color: lock.withAlpha(lock.brushedSilver, 0.44)

    Rectangle {
      anchors.left: parent.left
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      width: 3
      color: lock.activeInput ? lock.brushedSilver : lock.starryBlue
    }

    Row {
      id: topBadgeRow
      anchors.centerIn: parent
      anchors.horizontalCenterOffset: 2
      spacing: 10

      Text {
        text: "◈"
        textFormat: Text.PlainText
        color: lock.starryBlue
        font.family: lock.monoFont
        font.pixelSize: Style.font.subtitle
        anchors.verticalCenter: parent.verticalCenter
      }

      Text {
        text: lock.fingerprintConfigured
          ? lock.fingerprintHint(lock.tr("BIOMETRIC READY")).toUpperCase()
          : "FEARFUL SYMMETRY  //  GALLERY PLATE HUD"
        textFormat: Text.PlainText
        color: lock.moonlitPlatinum
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.82)
        font.weight: Font.Medium
        font.letterSpacing: 2.4
        anchors.verticalCenter: parent.verticalCenter
      }
    }
  }

  // 3. Asymmetric Bottom-Left Plate-Info HUD Column
  Rectangle {
    id: hudBlock
    anchors.left: parent.left
    anchors.bottom: parent.bottom
    anchors.leftMargin: lock.marginX
    anchors.bottomMargin: lock.marginY
    width: lock.panelWidth
    height: blockCol.implicitHeight + 56
    radius: 2
    color: lock.hudPanel
    border.width: 1
    border.color: lock.withAlpha(lock.brushedSilver, 0.50)

    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.softShadow
      shadowBlur: 0.72
      shadowVerticalOffset: 10
    }

    // Left vertical gallery spine (Starry Slate-Blue -> Moonlit Platinum when typing)
    Rectangle {
      anchors.left: parent.left
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      anchors.margins: 6
      width: 2
      color: lock.activeInput ? lock.moonlitPlatinum : lock.starryBlue
    }

    // Inner muted slate-blue hairline frame
    Rectangle {
      anchors.fill: parent
      anchors.margins: 6
      color: "transparent"
      border.width: 1
      border.color: lock.withAlpha(lock.slateBlue, 0.42)
    }

    // Delicate brushed-silver corner pips on right edge
    Rectangle { x: parent.width - 14; y: 11; width: 4; height: 4; color: lock.brushedSilver }
    Rectangle { x: parent.width - 14; y: parent.height - 15; width: 4; height: 4; color: lock.starryBlue }

    Column {
      id: blockCol
      anchors.left: parent.left
      anchors.right: parent.right
      anchors.verticalCenter: parent.verticalCenter
      anchors.leftMargin: 28
      anchors.rightMargin: 24
      spacing: 12

      // Exhibition plate eyebrow row
      Row {
        visible: !lock.hideTime
        width: parent.width
        spacing: 10

        Rectangle {
          width: 16
          height: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.starryBlue
        }

        Text {
          text: "EXHIBITION SERIES"
          textFormat: Text.PlainText
          color: lock.brushedSilver
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.78)
          font.weight: Font.Medium
          font.letterSpacing: 2.6
        }

        Text {
          text: "//  GALLERY 00–10"
          textFormat: Text.PlainText
          color: lock.starryBlue
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.78)
          font.weight: Font.Medium
          font.letterSpacing: 2.0
        }
      }

      // Refined Serif Clock (HH:mm) in Moonlit Platinum
      Text {
        visible: !lock.hideTime
        width: parent.width
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.moonlitPlatinum
        font.family: lock.serifFont
        font.pixelSize: Math.round(Style.font.baseSize * 6.2)
        font.weight: Font.Normal
        font.letterSpacing: 5
        minimumPixelSize: 30
        fontSizeMode: Text.HorizontalFit
        lineHeight: 0.92
      }

      // Plate-Info Spec Strip (Gallery Shadow surface + cool silver/slate swatches)
      Rectangle {
        visible: !lock.hideTime
        width: parent.width
        height: 28
        color: lock.shadowStrip
        border.width: 1
        border.color: lock.coolSlate

        Row {
          anchors.left: parent.left
          anchors.leftMargin: 10
          anchors.verticalCenter: parent.verticalCenter
          spacing: 5

          Rectangle { width: 3; height: 13; color: lock.moonlitPlatinum }
          Rectangle { width: 3; height: 13; color: lock.starryBlue }
          Rectangle { width: 2; height: 13; color: lock.coolMist }

          Item { width: 4; height: 1 }

          Text {
            text: "PLATE // #0F1117"
            textFormat: Text.PlainText
            color: lock.brushedSilver
            font.family: lock.monoFont
            font.pixelSize: Math.round(Style.font.baseSize * 0.72)
            font.weight: Font.Medium
            font.letterSpacing: 1.8
            anchors.verticalCenter: parent.verticalCenter
          }
        }

        Row {
          anchors.right: parent.right
          anchors.rightMargin: 10
          anchors.verticalCenter: parent.verticalCenter
          spacing: 6

          Text {
            text: "SILVER ◈ SLATE"
            textFormat: Text.PlainText
            color: lock.starryBlue
            font.family: lock.monoFont
            font.pixelSize: Math.round(Style.font.baseSize * 0.72)
            font.weight: Font.Medium
            anchors.verticalCenter: parent.verticalCenter
          }

          Rectangle { width: 5; height: 5; anchors.verticalCenter: parent.verticalCenter; color: lock.brushedSilver }
          Rectangle { width: 5; height: 5; anchors.verticalCenter: parent.verticalCenter; color: lock.starryBlue }
          Rectangle { width: 5; height: 5; anchors.verticalCenter: parent.verticalCenter; color: lock.brightMist }
        }
      }

      // Date + live weather column
      Column {
        visible: !lock.hideTime
        spacing: 3

        Text {
          text: (lock.date("dddd") + "  //  " + lock.date("d MMM yyyy")).toUpperCase()
          textFormat: Text.PlainText
          color: lock.brushedSilver
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.92)
          font.weight: Font.Medium
          font.letterSpacing: 2.2
        }

        Text {
          visible: lock.weatherDisplay.length > 0
          text: lock.weatherDisplay
          textFormat: Text.PlainText
          color: lock.starryBlue
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.weight: Font.Medium
          font.letterSpacing: 1.8
        }
      }

      // Gallery Shadow password field
      PasswordField {
        id: field
        lock: lock
        width: parent.width
        height: 46
        radius: 2
        outlineThickness: 1
        showLockGlyph: true
        shakeOnFail: true
        textAlignment: TextInput.AlignLeft
        placeholder: lock.tr("PASSCODE")
        color: lock.shadowStrip
        textColor: lock.moonlitPlatinum
        mutedColor: lock.mutedSlate
        accentColor: lock.slateBlue
        errorColor: lock.mutedCrimson
        outlineColor: lock.activeInput ? lock.starryBlue : lock.withAlpha(lock.brushedSilver, 0.42)
        outlineErrorColor: lock.mutedCrimson
      }

      Binding {
        target: field.input
        property: "color"
        value: field.revealed ? lock.moonlitPlatinum : lock.brushedSilver
      }

      // Footer status row
      Row {
        width: parent.width
        spacing: 8
        opacity: lock.snapshotMode ? 0 : 1

        Rectangle {
          width: 14
          height: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.failedAttempts > 0 ? lock.mutedCrimson : lock.starryBlue
        }

        Text {
          text: lock.failedAttempts > 0
            ? lock.tr(lock.failedAttempts === 1 ? "1 AUTHENTICATION FAILURE" : "%1 AUTHENTICATION FAILURES").arg(lock.failedAttempts)
            : (lock.userName.toUpperCase() + "  •  UNLOCK / ENTER")
          textFormat: Text.PlainText
          color: lock.failedAttempts > 0 ? lock.mutedCrimson : lock.brushedSilver
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.weight: Font.Medium
          font.letterSpacing: 1.8
        }
      }
    }
  }
}
