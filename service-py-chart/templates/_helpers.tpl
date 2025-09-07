{{/* --------------------------------------------------
Return the simple chart name
-------------------------------------------------- */}}
{{- define "service-py.name" -}}
{{- .Chart.Name -}}
{{- end -}}

{{/* --------------------------------------------------
Return the fully qualified app name (release + chart)
Truncated to 63 chars to comply with k8s naming rules
-------------------------------------------------- */}}
{{- define "service-py.fullname" -}}
{{- printf "%s-%s" .Release.Name .Chart.Name | trunc 63 | trimSuffix "-" -}}
{{- end -}}

