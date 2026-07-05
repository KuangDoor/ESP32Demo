#include <Arduino.h>
#include <WiFi.h>
#include <WebServer.h>               // ESP32 自带的 HTTP 服务器库
#include "credentials.h"             // Wi-Fi 密码（不进 git）
#include "generated/index_html.h"    // 前端 HTML 契约（embed_web.py 生成，勿手改）

WebServer server(80); // 监听 80 端口（HTTP 默认，浏览器不用带端口）

// ===== 路由处理函数 =====

void handleRoot()
{ // 路径 /：返回控制网页（HTML 来自前端工程 web/index.html）
  String html = String(INDEX_HTML);                               // 复制成可修改的 String
  html.replace("__STATUS__", digitalRead(2) ? "💡 亮" : "⚫ 灭"); // 模板替换占位符
  server.send(200, "text/html", html);
  Serial.println("[网页] 有人访问了首页 /");
}

void handleOn()
{ // 路径 /on：点灯 + 跳回首页
  digitalWrite(2, HIGH);
  Serial.println("[硬件] LED 已点亮");
  server.sendHeader("Location", "/"); // HTTP 重定向
  server.send(303);                   // 303 = 跳转到 /
}

void handleOff()
{ // 路径 /off：灭灯 + 跳回首页
  digitalWrite(2, LOW);
  Serial.println("[硬件] LED 已熄灭");
  server.sendHeader("Location", "/");
  server.send(303);
}

// ===== setup：连 Wi-Fi + 启动服务 =====

void setup()
{
  Serial.begin(115200);
  delay(500);
  pinMode(2, OUTPUT);

  WiFi.begin(WIFI_SSID, WIFI_PASS);
  Serial.print("连 Wi-Fi");
  while (WiFi.status() != WL_CONNECTED)
  {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\n✅ Wi-Fi 连上");
  Serial.print("🌐 ESP32 IP: ");
  Serial.println(WiFi.localIP()); // ← 记住这个 IP，手机要访问它
  Serial.println("   手机连同一个 Wi-Fi，浏览器输入上面的 IP");

  server.on("/", handleRoot); // 注册路由表
  server.on("/on", handleOn);
  server.on("/off", handleOff);
  server.begin(); // 启动 HTTP 服务
  Serial.println("🚀 HTTP 服务已启动（端口 80）");
}

void loop()
{
  server.handleClient(); // 持续接待浏览器请求（必须放 loop）
}
