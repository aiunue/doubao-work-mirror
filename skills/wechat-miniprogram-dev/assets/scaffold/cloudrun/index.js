const express = require('express')
const app = express()

app.use(express.json())

app.get('/', (req, res) => {
  // 小程序 callContainer 请求会自动带上用户信息头
  res.json({ ok: true, openid: req.headers['x-wx-openid'] || null })
})

app.post('/api/echo', (req, res) => {
  res.json({ ok: true, data: req.body })
})

// 必须监听 0.0.0.0，端口必须与发布时填写的容器端口一致
const port = process.env.PORT || 80
app.listen(port, '0.0.0.0', () => {
  console.log('服务启动成功，端口：', port)
})
