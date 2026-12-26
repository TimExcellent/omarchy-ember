import QtQuick
import Quickshell
import Quickshell.Io
import qs.Commons as Commons
import qs.Ui

BarWidget {
    id: root
    moduleName: "tmd.ember"
    implicitWidth: button.implicitWidth
    implicitHeight: button.implicitHeight
    readonly property string base: Quickshell.env("HOME") + "/.local/state/omarchy/"
    property bool lit: false
    property bool scheduled: false
    property string startTime: "21:00"
    property string endTime: "07:00"

    Commons.Translations { id: strings; directory: Qt.resolvedUrl("i18n") }
    FileView {
        path: root.base + "current/theme.name"
        watchChanges: true
        onFileChanged: reload()
        onLoaded: root.lit = text().trim() === "ember-night"
    }
    FileView {
        id: settingsFile
        path: root.base + "ember/settings.json"
        watchChanges: true
        printErrors: false
        onFileChanged: reload()
        onLoadFailed: root.scheduled = false
        onLoaded: {
            try {
                const data = JSON.parse(text())
                root.startTime = data.start || "21:00"
                root.endTime = data.end || "07:00"
                root.scheduled = data.auto === true
            } catch (_) { root.scheduled = false }
        }
    }
    function runEmber(action) {
        if (!job.running) {
            job.command = [Quickshell.env("HOME") + "/.config/omarchy/plugins/tmd.ember/ember", action]
            job.running = true
        }
    }
    Process {
        id: job
        onExited: settingsRefresh.restart()
    }
    Timer {
        id: settingsRefresh
        interval: 100
        onTriggered: settingsFile.reload()
    }
    Timer {
        interval: 30000
        running: root.scheduled
        repeat: true
        triggeredOnStart: true
        property string checked: ""
        onRunningChanged: if (!running) checked = ""
        onTriggered: {
            const now = new Date()
            const time = Qt.formatTime(now, "HH:mm")
            const tag = Qt.formatDate(now, "yyyy-MM-dd") + (time >= root.startTime) + (time >= root.endTime)
            if (checked !== tag && !job.running) {
                checked = tag
                root.runEmber("tick")
            }
        }
    }
    WidgetButton {
        id: button
        anchors.fill: parent
        bar: root.bar
        text: (root.lit ? "󰃠" : "󰃟") + (root.scheduled ? " 󰥔" : "")
        tooltipText: root.scheduled ? strings.t("auto").arg(root.startTime).arg(root.endTime) : strings.t("manual")
        onPressed: function(mouseButton) {
            if (mouseButton === Qt.LeftButton) root.runEmber("toggle")
            if (mouseButton === Qt.RightButton) root.runEmber("schedule")
        }
    }
}
