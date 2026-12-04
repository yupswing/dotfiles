# sandbox

sbx-run () {
    sbx run --name "${1:-dev}"
}

sbx-shell () {
    sbx exec -it "${1:-dev}" bash
}

sbx-private () {
    sbx run --name "${1:-dev}" -- --settings '{"disableRemoteControl":true,"enableArtifact":false,"disableClaudeAiConnectors":true,"permissions":{"deny":["RemoteTrigger","SendToProject","SendToProjectContext","DesignSync","SendFeedback"]}}'
}
