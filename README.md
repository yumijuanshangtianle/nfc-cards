# 足脊健康风险卡

这是 NFC 科普卡牌网页的本地静态文件。

## 线上访问

GitHub Pages:

```text
https://yumijuanshangtianle.github.io/nfc-cards/
```

单个卡牌页面：

```text
https://yumijuanshangtianle.github.io/nfc-cards/cards/01/
```

## 本地预览

在 `nfc-cards` 目录中运行：

```bash
python3 -m http.server 8000
```

然后在浏览器打开：

```text
http://localhost:8000/
```

测试单个卡牌页面：

```text
http://localhost:8000/cards/01/
```

## 上传 OSS 时的目录

上传阿里云 OSS 时，应上传 `nfc-cards` 文件夹里面的内容，而不是把 `nfc-cards` 整个文件夹作为一层上传。

OSS 根目录最后应该看到：

```text
index.html
assets/
cards/
```
