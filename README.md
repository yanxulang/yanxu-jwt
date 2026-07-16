# 言签

言签（`yanxu-jwt`）是纯言序的 JSON Web Token 库，提供可审计的 HS256
签发、验证、标准声明策略、二进制密钥和安全密钥轮换。它固定算法，不根据不可信
头部选择实现；签名使用标准库 HMAC-SHA-256 与恒时比较。

## 能力

- 严格、无填充的 URL Base64，支持任意字节与 UTF-8 文字；
- 32–4096 字节的文字或二进制 HMAC 密钥；
- `iat`、`nbf`、`exp`、`iss`、`aud`、`sub`、`jti` 的签发和验证策略；
- 本地 `kid` 密钥集轮换，不读取远程或内嵌密钥引用；
- 32768 字符令牌上限、安全整数日期、最长 300 秒时差；
- 稳定 `YANQIAN_*` 错误详情，以及 Python 标准库双向互操作门禁；
- 树解释器与字节码 VM、最低与当前工具链、Ubuntu/macOS/Windows 门禁。

## 安装

使用言包添加稳定版本：

```sh
yanbao add 言签 --git https://github.com/yanxulang/yanxu-jwt.git --version '^1.0'
```

```yanxu
引「包:言签」为 言签；

定 当前密钥：文 为 「abcdef0123456789abcdef0123456789」；
定 密钥集：典 为 {「2026-01」：「0123456789abcdef0123456789abcdef」，「2026-07」：当前密钥}；

定 令牌：文 为 言签.签发标准带标识（{「role」：「admin」}，当前密钥，「2026-07」，{「当前秒」：1700000000，「有效秒」：900，「iss」：「服务」，「aud」：「前端」，「sub」：「user-42」}）；

定 声明：典 为 言签.验证密钥集（令牌，密钥集，{「当前秒」：1700000100，「签发者」：「服务」，「受众」：「前端」，「主题」：「user-42」，「需要过期」：真，「最大寿命秒」：900}）；
```

生产密钥应由密码学安全随机源生成，并存放在专门的密钥系统中。不要把示例常量用于
真实签名。`解析未验证`的全部返回值均不可信，绝不能用于认证或授权。

## 文档

- [使用指南](docs/GUIDE.md)
- [完整 API](docs/API.md)
- [错误模型](docs/ERRORS.md)
- [安全模型](docs/SECURITY_MODEL.md)
- [架构](docs/ARCHITECTURE.md)
- [性能与预算](docs/PERFORMANCE.md)
- [兼容性](COMPATIBILITY.md)
- [1.0 发布说明](docs/RELEASE_NOTES_1.0.0.md)
- [安全报告政策](SECURITY.md)与[贡献指南](CONTRIBUTING.md)

本项目采用 MIT 许可证。
