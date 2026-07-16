# 错误模型

言签内部错误消息以稳定前缀抛出。运行时的原始`误.代码`可能是通用抛出代码，调用方
应在`救`中调用`错误详情（所误）`，读取其`代码`字段。

| 代码 | 含义 | 常见处理 |
| --- | --- | --- |
| `YANQIAN_BASE64` | 非法、填充或非规范 URL Base64 | 拒绝令牌 |
| `YANQIAN_JSON` | 签发声明无法序列化 | 修复服务端输入 |
| `YANQIAN_FORMAT` | 长度、段数、空段或 JSON 对象格式错误 | 拒绝令牌 |
| `YANQIAN_ALGORITHM` | `alg`缺失或不是 HS256 | 拒绝令牌并审计 |
| `YANQIAN_HEADER` | `typ`、`crit`或远程/内嵌密钥头不允许 | 拒绝令牌 |
| `YANQIAN_KEY` | 单密钥类型或长度不安全 | 修复受信任配置 |
| `YANQIAN_KEY_ID` | `kid`非法、缺失、未知或与策略不符 | 同步轮换配置 |
| `YANQIAN_KEY_SET` | 密钥集数量或值类型错误 | 修复受信任配置 |
| `YANQIAN_SIGNATURE` | 签名编码、长度或值不符 | 拒绝令牌 |
| `YANQIAN_CLAIM` | 声明缺失、类型、日期、顺序或寿命错误 | 拒绝令牌 |
| `YANQIAN_CLAIM_RESERVED` | 标准签发附加声明覆盖保留字段 | 修复服务端输入 |
| `YANQIAN_OPTION` | 配置未知、类型错误或超限 | 修复受信任策略 |
| `YANQIAN_EXPIRED` | 当前时间已到或超过`exp`（扣除宽限后） | 重新认证/刷新 |
| `YANQIAN_NOT_YET` | 尚未到`nbf` | 稍后重试或检查时钟 |
| `YANQIAN_ISSUER` | `iss`不匹配 | 拒绝令牌 |
| `YANQIAN_AUDIENCE` | `aud`不包含预期受众 | 拒绝令牌 |
| `YANQIAN_SUBJECT` | `sub`不匹配 | 拒绝令牌 |
| `YANQIAN_TOKEN_ID` | `jti`不匹配 | 拒绝令牌 |
| `YANQIAN_RUNTIME` | 非言签错误被统一包装 | 查看源代码、位置与踪迹 |

`错误详情`另返回`消息`、`源代码`、`类别`、`位置`和`踪迹`。这些字段适合内部诊断，
不承诺作为程序分支协议，也可能包含源码位置；外部响应只应暴露经过映射的通用信息。
