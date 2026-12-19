// Fearful Symmetry — Centered Fine-Art Gallery Plaque Lockscreen Design
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Features a centered Moonlit Platinum (#e2e7f0) gallery-plaque clock framed by
// thin brushed-silver (#c8cdd8) and muted slate-blue (#6e95c9) hairline rules on
// Obsidian Midnight (#0f1117).
// Edit here or with:
//   omarchy-shell lock editDesign my-fearfulsymmetrycenter
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 2

  // Fearful Symmetry — Cool Silver & Slate-Blue Gallery Palette
  readonly property color obsidianMidnight: "#0f1117"
  readonly property color galleryShadow: "#0b0d12"
  readonly property color selectionSlate: "#1f2633"
  readonly property color coolSlate: "#2b313e"
  readonly property color cardSurface: Qt.rgba(15 / 255, 17 / 255, 23 / 255, 0.90)
  readonly property color inputFill: Qt.rgba(11 / 255, 13 / 255, 18 / 255, 0.94)
  readonly property color softShadow: Qt.rgba(4 / 255, 5 / 255, 9 / 255, 0.68)
  readonly property color brushedSilver: "#c8cdd8"
  readonly property color moonlitPlatinum: "#e2e7f0"
  readonly property color mutedSlate: "#647084"
  readonly property color slateBlue: "#6e95c9"
  readonly property color starryBlue: "#89b4e8"
  readonly property color coolMist: "#7aa8b8"
  readonly property color brightMist: "#9cc4d4"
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

  // 1. Active Fearful Symmetry gallery wallpaper with subtle museum vignette
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.06
    dim: 0.16
    contrast: 0.03
    vignette: true
    vignetteTop: 0.24
    vignetteMiddle: 0.04
    vignetteBottom: 0.34
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Centered Gallery Plaque Clock Card on Obsidian Midnight (#0f1117)
  Rectangle {
    id: centerPlaque
    visible: !lock.hideTime
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.bottom: authStack.top
    anchors.bottomMargin: Math.round(Math.max(36, Math.min(72, lock.height * 0.056)))
    width: Math.max(clockCol.implicitWidth + 168, 600)
    height: clockCol.implicitHeight + 92
    radius: 2
    color: lock.cardSurface
    border.width: 1
    border.color: lock.withAlpha(lock.brushedSilver, 0.52)
    clip: true

    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.softShadow
      shadowBlur: 0.78
      shadowVerticalOffset: 12
    }

    // Inner muted slate-blue double hairline frame
    Rectangle {
      anchors.fill: parent
      anchors.margins: 8
      radius: 1
      color: "transparent"
      border.width: 1
      border.color: lock.withAlpha(lock.slateBlue, 0.48)
    }

    // Fine-art brushed-silver & slate-blue museum corner brackets
    Canvas {
      id: galleryBrackets
      anchors.fill: parent
      onPaint: {
        var ctx = getContext("2d")
        ctx.clearRect(0, 0, width, height)
        var pad = 13
        var arm = 28
        ctx.lineWidth = 1.6
        ctx.lineCap = "square"

        // Top corners: Brushed Silver (#c8cdd8)
        ctx.strokeStyle = "#c8cdd8"
        ctx.beginPath()
        ctx.moveTo(pad, pad + arm)
        ctx.lineTo(pad, pad)
        ctx.lineTo(pad + arm, pad)
        ctx.moveTo(width - pad - arm, pad)
        ctx.lineTo(width - pad, pad)
        ctx.lineTo(width - pad, pad + arm)
        ctx.stroke()

        // Bottom corners: Starry Slate-Blue (#6e95c9)
        ctx.strokeStyle = "#6e95c9"
        ctx.beginPath()
        ctx.moveTo(pad, height - pad - arm)
        ctx.lineTo(pad, height - pad)
        ctx.lineTo(pad + arm, height - pad)
        ctx.moveTo(width - pad - arm, height - pad)
        ctx.lineTo(width - pad, height - pad)
        ctx.lineTo(width - pad, height - pad - arm)
        ctx.stroke()

        // Subtle inner gallery registration dots
        ctx.fillStyle = "#89b4e8"
        ctx.beginPath()
        ctx.arc(pad + 6, pad + 6, 1.8, 0, Math.PI * 2)
        ctx.arc(width - pad - 6, pad + 6, 1.8, 0, Math.PI * 2)
        ctx.arc(pad + 6, height - pad - 6, 1.8, 0, Math.PI * 2)
        ctx.arc(width - pad - 6, height - pad - 6, 1.8, 0, Math.PI * 2)
        ctx.fill()
      }
      onWidthChanged: requestPaint()
      onHeightChanged: requestPaint()
    }

    Column {
      id: clockCol
      anchors.centerIn: parent
      spacing: 10

      // Gallery exhibition eyebrow
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 16

        Rectangle {
          width: 34; height: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.withAlpha(lock.brushedSilver, 0.72)
        }

        Text {
          text: "FEARFUL SYMMETRY  •  GALLERY EDITION"
          textFormat: Text.PlainText
          color: lock.brushedSilver
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.80)
          font.weight: Font.Medium
          font.letterSpacing: 3.2
        }

        Rectangle {
          width: 34; height: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.withAlpha(lock.slateBlue, 0.80)
        }
      }

      // Centered Moonlit Platinum (#e2e7f0) Clock with Starry Slate-Blue Colon
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 8

        Text {
          text: lock.clock("HH")
          textFormat: Text.PlainText
          color: lock.moonlitPlatinum
          font.family: lock.serifFont
          font.pixelSize: Math.round(Style.font.baseSize * 8.2)
          font.weight: Font.Normal
          font.letterSpacing: 6
        }

        Text {
          text: ":"
          textFormat: Text.PlainText
          color: lock.starryBlue
          font.family: lock.serifFont
          font.pixelSize: Math.round(Style.font.baseSize * 7.2)
          font.weight: Font.Normal
          anchors.verticalCenter: parent.verticalCenter
          anchors.verticalCenterOffset: -6
        }

        Text {
          text: lock.clock("mm")
          textFormat: Text.PlainText
          color: lock.moonlitPlatinum
          font.family: lock.serifFont
          font.pixelSize: Math.round(Style.font.baseSize * 8.2)
          font.weight: Font.Normal
          font.letterSpacing: 6
        }
      }

      // Fine-art brushed-silver & slate-blue hairline rule with crescent medallion
      Canvas {
        anchors.horizontalCenter: parent.horizontalCenter
        width: 380
        height: 28
        onPaint: {
          var ctx = getContext("2d")
          ctx.clearRect(0, 0, width, height)
          var cy = height / 2
          var cx = width / 2

          var gL = ctx.createLinearGradient(8, 0, cx - 26, 0)
          gL.addColorStop(0, "rgba(110,149,201,0.0)")
          gL.addColorStop(1, "rgba(200,205,216,0.85)")
          ctx.fillStyle = gL
          ctx.fillRect(8, cy - 1, cx - 34, 1.2)

          var gR = ctx.createLinearGradient(cx + 26, 0, width - 8, 0)
          gR.addColorStop(0, "rgba(200,205,216,0.85)")
          gR.addColorStop(1, "rgba(110,149,201,0.0)")
          ctx.fillStyle = gR
          ctx.fillRect(cx + 26, cy - 1, cx - 34, 1.2)

          ctx.fillStyle = "rgba(110,149,201,0.38)"
          ctx.fillRect(46, cy + 2, cx - 72, 0.8)
          ctx.fillRect(cx + 26, cy + 2, cx - 72, 0.8)

          // Central celestial ring & diamond
          ctx.beginPath()
          ctx.arc(cx, cy, 9.5, 0, Math.PI * 2)
          ctx.fillStyle = "#0b0d12"
          ctx.fill()
          ctx.strokeStyle = "#c8cdd8"
          ctx.lineWidth = 1.1
          ctx.stroke()

          ctx.beginPath()
          ctx.moveTo(cx, cy - 4.5)
          ctx.lineTo(cx + 4.5, cy)
          ctx.lineTo(cx, cy + 4.5)
          ctx.lineTo(cx - 4.5, cy)
          ctx.closePath()
          ctx.fillStyle = "#89b4e8"
          ctx.fill()
        }
      }

      // Date readout
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 2
        text: (lock.date("dddd") + "  •  " + lock.date("MMMM d, yyyy")).toUpperCase()
        textFormat: Text.PlainText
        color: lock.brushedSilver
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.96)
        font.weight: Font.Medium
        font.letterSpacing: 2.8
      }

      // Live weather readout
      Text {
        visible: lock.weatherDisplay.length > 0
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 2
        text: lock.weatherDisplay
        textFormat: Text.PlainText
        color: lock.starryBlue
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.88)
        font.weight: Font.Medium
        font.letterSpacing: 2.2
      }
    }
  }

  // 3. Centered Gallery Shadow Password Field & Status Plaque
  Column {
    id: authStack
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.verticalCenter: parent.verticalCenter
    anchors.verticalCenterOffset: Math.round(lock.height * 0.17)
    spacing: 14

    PasswordField {
      id: field
      lock: lock
      anchors.horizontalCenter: parent.horizontalCenter
      width: 376
      height: 50
      radius: 2
      outlineThickness: 1
      showLockGlyph: false
      shakeOnFail: true
      textAlignment: TextInput.AlignHCenter
      placeholder: lock.tr("ENTER PASSCODE")
      color: lock.inputFill
      textColor: lock.moonlitPlatinum
      mutedColor: lock.mutedSlate
      accentColor: lock.slateBlue
      errorColor: lock.mutedCrimson
      outlineColor: lock.activeInput ? lock.starryBlue : lock.withAlpha(lock.brushedSilver, 0.45)
      outlineErrorColor: lock.mutedCrimson
    }

    Binding {
      target: field.input
      property: "color"
      value: field.revealed ? lock.moonlitPlatinum : lock.brushedSilver
    }

    Rectangle {
      anchors.horizontalCenter: parent.horizontalCenter
      opacity: lock.snapshotMode ? 0 : 1
      width: statusText.implicitWidth + 32
      height: 28
      radius: 2
      color: lock.cardSurface
      border.width: 1
      border.color: lock.failedAttempts > 0 ? lock.mutedCrimson : lock.withAlpha(lock.slateBlue, 0.52)

      Text {
        id: statusText
        anchors.centerIn: parent
        text: lock.failedAttempts > 0
          ? lock.tr(lock.failedAttempts === 1 ? "1 AUTHENTICATION FAILURE" : "%1 AUTHENTICATION FAILURES").arg(lock.failedAttempts)
          : (lock.userName.toUpperCase() + "  //  FEARFUL SYMMETRY  •  PRESS ENTER")
        textFormat: Text.PlainText
        color: lock.failedAttempts > 0 ? lock.mutedCrimson : lock.brushedSilver
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.80)
        font.weight: Font.Medium
        font.letterSpacing: 2.2
      }
    }
  }
}
