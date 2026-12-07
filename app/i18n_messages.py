"""오류 메시지 번역 카탈로그 — scripts/i18n/build_server_catalogs.py 가 생성한다. 직접 고치지 않는다."""

CATALOG = {
 "exact": {
  "Pod 를 찾을 수 없습니다.": {
   "en": "Pod not found.",
   "es": "No se encontró el Pod.",
   "ja": "Pod が見つかりません。",
   "zh": "未找到 Pod。"
  },
  "Pod 를 찾을 수 없습니다. 이미 종료된 배포의 Pod 는 클러스터에 남아 있지 않습니다.": {
   "en": "Pod not found. Pods of deployments that have already ended no longer remain in the cluster.",
   "es": "No se encontró el Pod. Los Pods de despliegues ya finalizados no permanecen en el clúster.",
   "ja": "Pod が見つかりません。すでに終了したデプロイの Pod はクラスターに残っていません。",
   "zh": "未找到 Pod。已结束部署的 Pod 不会保留在集群中。"
  },
  "k8s API 에 연결할 수 없습니다.": {
   "en": "Cannot connect to the k8s API.",
   "es": "No se puede conectar con la API de k8s.",
   "ja": "k8s API に接続できません。",
   "zh": "无法连接到 k8s API。"
  },
  "kubeconfig 를 해석할 수 없습니다(YAML 오류).": {
   "en": "Cannot parse the kubeconfig (YAML error).",
   "es": "No se puede interpretar el kubeconfig (error de YAML).",
   "ja": "kubeconfig を解釈できません (YAML エラー)。",
   "zh": "无法解析 kubeconfig (YAML 错误)。"
  },
  "kubeconfig 에 API 서버 주소(server)가 없습니다.": {
   "en": "The kubeconfig has no API server address (server).",
   "es": "El kubeconfig no tiene dirección del servidor de API (server).",
   "ja": "kubeconfig に API サーバーアドレス (server) がありません。",
   "zh": "kubeconfig 中没有 API 服务器地址 (server)。"
  },
  "kubeconfig 형식이 올바르지 않습니다.": {
   "en": "The kubeconfig format is invalid.",
   "es": "El formato del kubeconfig no es válido.",
   "ja": "kubeconfig の形式が正しくありません。",
   "zh": "kubeconfig 格式无效。"
  },
  "namespace 와 pod 는 필수입니다.": {
   "en": "namespace and pod are required.",
   "es": "namespace y pod son obligatorios.",
   "ja": "namespaceとpodは必須です。",
   "zh": "namespace和pod为必填项。"
  },
  "권한이 없습니다.": {
   "en": "You do not have permission.",
   "es": "No tiene permiso.",
   "ja": "権限がありません。",
   "zh": "没有权限。"
  },
  "내부 서버 오류가 발생했습니다.": {
   "en": "An internal server error occurred.",
   "es": "Se produjo un error interno del servidor.",
   "ja": "内部サーバーエラーが発生しました。",
   "zh": "发生内部服务器错误。"
  },
  "다른 클러스터에 붙을 설정(K8S_CLUSTER_SERVICE_URL)이 없습니다.": {
   "en": "There is no setting for connecting to another cluster (K8S_CLUSTER_SERVICE_URL).",
   "es": "No hay configuración para conectarse a otro clúster (K8S_CLUSTER_SERVICE_URL).",
   "ja": "別のクラスターに接続するための設定(K8S_CLUSTER_SERVICE_URL)がありません。",
   "zh": "没有连接其他集群的设置(K8S_CLUSTER_SERVICE_URL)。"
  },
  "대상을 찾을 수 없습니다.": {
   "en": "The target could not be found.",
   "es": "No se encontró el destino.",
   "ja": "対象が見つかりません。",
   "zh": "找不到目标。"
  },
  "등록되지 않은 클러스터입니다.": {
   "en": "This cluster is not registered.",
   "es": "Este clúster no está registrado.",
   "ja": "登録されていないクラスターです。",
   "zh": "未注册的集群。"
  },
  "로그 스트림이 끊겼습니다.": {
   "en": "The log stream was disconnected.",
   "es": "Se interrumpió el flujo de registros.",
   "ja": "ログストリームが切断されました。",
   "zh": "日志流已中断。"
  },
  "이 Pod 를 조회할 권한이 없습니다.": {
   "en": "You do not have permission to view this Pod.",
   "es": "No tiene permiso para consultar este Pod.",
   "ja": "このPodを参照する権限がありません。",
   "zh": "您无权查看此 Pod。"
  },
  "이 Pod 의 로그를 읽을 권한이 없습니다.": {
   "en": "You do not have permission to read the logs of this Pod.",
   "es": "No tiene permiso para leer los registros de este Pod.",
   "ja": "このPodのログを読む権限がありません。",
   "zh": "您无权读取此 Pod 的日志。"
  },
  "이 클러스터에 등록된 kubeconfig 가 없습니다. 클러스터 관리에서 등록하세요.": {
   "en": "No kubeconfig is registered for this cluster. Register one in Cluster Management.",
   "es": "No hay ningún kubeconfig registrado para este clúster. Regístrelo en la gestión de clústeres.",
   "ja": "このクラスターに登録されたkubeconfigがありません。クラスター管理で登録してください。",
   "zh": "此集群未注册 kubeconfig。请在集群管理中注册。"
  },
  "인증이 필요합니다.": {
   "en": "Authentication is required.",
   "es": "Se requiere autenticación.",
   "ja": "認証が必要です。",
   "zh": "需要身份验证。"
  },
  "클러스터 관리 서비스에 연결할 수 없습니다.": {
   "en": "Cannot connect to the cluster management service.",
   "es": "No se puede conectar con el servicio de gestión de clústeres.",
   "ja": "クラスター管理サービスに接続できません。",
   "zh": "无法连接到集群管理服务。"
  },
  "클러스터 밖에서는 로그를 읽을 수 없습니다.": {
   "en": "Logs cannot be read outside the cluster.",
   "es": "No se pueden leer los registros fuera del clúster.",
   "ja": "クラスター外ではログを読み取れません。",
   "zh": "在集群外无法读取日志。"
  },
  "클러스터 접속 정보 형식이 올바르지 않습니다.": {
   "en": "The cluster connection information format is invalid.",
   "es": "El formato de la información de conexión del clúster no es válido.",
   "ja": "クラスター接続情報の形式が正しくありません。",
   "zh": "集群连接信息格式无效。"
  },
  "트랜잭션 검색은 관리자만 쓸 수 있습니다.": {
   "en": "Transaction search can only be used by administrators.",
   "es": "La búsqueda de transacciones solo pueden usarla los administradores.",
   "ja": "トランザクション検索は管理者のみ使用できます。",
   "zh": "事务搜索仅限管理员使用。"
  },
  "트레이스 ID 는 32자리 16진수입니다.": {
   "en": "A trace ID is a 32-digit hexadecimal number.",
   "es": "Un ID de trace es un número hexadecimal de 32 dígitos.",
   "ja": "トレースIDは32桁の16進数です。",
   "zh": "追踪 ID 是 32 位十六进制数。"
  },
  "트레이스 저장소(TEMPO_URL)가 설정되지 않았습니다.": {
   "en": "The trace store (TEMPO_URL) is not configured.",
   "es": "El almacén de traces (TEMPO_URL) no está configurado.",
   "ja": "トレースストア(TEMPO_URL)が設定されていません。",
   "zh": "未配置追踪存储(TEMPO_URL)。"
  },
  "트레이스를 찾을 수 없습니다(보존 기간이 지났거나 아직 저장되지 않았습니다).": {
   "en": "Trace not found (the retention period may have passed or it has not been stored yet).",
   "es": "No se encontró el trace (puede que haya pasado el período de retención o que aún no se haya guardado).",
   "ja": "トレースが見つかりません(保存期間が過ぎたか、まだ保存されていません)。",
   "zh": "找不到追踪记录(可能已超过保留期限或尚未保存)。"
  }
 },
 "patterns": [
  {
   "en": "Failed to get the Pod status ({0}).",
   "es": "No se pudo obtener el estado del Pod ({0}).",
   "ja": "Podの状態を取得できませんでした({0})。",
   "ko": "Pod 상태를 가져오지 못했습니다({0}).",
   "re": "^Pod\\ 상태를\\ 가져오지\\ 못했습니다\\((.+?)\\)\\.$",
   "zh": "获取 Pod 状态失败({0})。"
  },
  {
   "en": "Unable to parse {0} in the kubeconfig.",
   "es": "No se puede interpretar {0} del kubeconfig.",
   "ja": "kubeconfigの{0}を解析できません。",
   "ko": "kubeconfig 의 {0} 를 해석할 수 없습니다.",
   "re": "^kubeconfig\\ 의\\ (.+?)\\ 를\\ 해석할\\ 수\\ 없습니다\\.$",
   "zh": "无法解析 kubeconfig 中的 {0}。"
  },
  {
   "en": "Could not retrieve logs ({0}).",
   "es": "No se pudieron obtener los registros ({0}).",
   "ja": "ログを取得できませんでした({0})。",
   "ko": "로그를 가져오지 못했습니다({0}).",
   "re": "^로그를\\ 가져오지\\ 못했습니다\\((.+?)\\)\\.$",
   "zh": "无法获取日志({0})。"
  },
  {
   "en": "Failed to get cluster connection information ({0}).",
   "es": "No se pudo obtener la información de conexión del clúster ({0}).",
   "ja": "クラスター接続情報を取得できませんでした({0})。",
   "ko": "클러스터 접속 정보를 가져오지 못했습니다({0}).",
   "re": "^클러스터\\ 접속\\ 정보를\\ 가져오지\\ 못했습니다\\((.+?)\\)\\.$",
   "zh": "无法获取集群连接信息({0})。"
  },
  {
   "en": "Cannot connect to the trace store: {0}",
   "es": "No se puede conectar con el almacén de trazas: {0}",
   "ja": "トレースストアに接続できません: {0}",
   "ko": "트레이스 저장소에 연결할 수 없습니다: {0}",
   "re": "^트레이스\\ 저장소에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到追踪存储:{0}"
  }
 ]
}
