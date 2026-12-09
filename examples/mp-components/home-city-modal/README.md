# 首页选择城市弹窗 — 原生小程序组件试转包

- **源设计稿**：`awe-home-city-modal.html`（`375×812`）
- **目标技术栈**：微信小程序原生 `WXML / WXSS / JS`（`750rpx`，`1px = 2rpx`）
- **样式底座**：直接复用现有 `app.wxss` + `style.wxss`（下半部新版 Figma Token）+ `originalStyle.wxss`

## 1. 快速接入示例

### 页面 `index.json`
```json
{
  "usingComponents": {
    "home-city-modal": "/components/home-city-modal/index"
  }
}
```

### 页面 `index.wxml`
```xml
<home-city-modal
  visible="{{showCityModal}}"
  selectedCity="{{currentCity}}"
  bind:select="handleCitySelect"
  bind:other="handleChooseOtherCity"
  bind:close="handleCloseCityModal"
/>
```

### 页面 `index.js`
```js
Page({
  data: {
    showCityModal: true,
    currentCity: ''
  },
  handleCitySelect(e) {
    const { city } = e.detail;
    this.setData({ currentCity: city, showCityModal: false });
    wx.showToast({ title: `已选择${city}，正在分配专属顾问`, icon: 'none' });
  },
  handleChooseOtherCity() {
    this.setData({ showCityModal: false });
    wx.navigateTo({ url: '/pages/city-list/index' });
  },
  handleCloseCityModal() {
    this.setData({ showCityModal: false });
  }
});
```

## 2. 本次转换已自动处理的关键细节

1. **剥离预览壳**：已移除 HTML 中的 `.ios-device`、`7088-8806` 状态栏、`7088-8807` 底部横条、`.mp-capsule` 胶囊和模拟首页骨架，仅保留生产级 `<home-city-modal>` 组件。
2. **100% 复用新版 Token**：全部对齐 `style.wxss` 下半部变量（`--color-other-mark`、`--color-text_title`、`--color-button-color_button_backgrond_brand_disabled`、`--spacing-a~5a`、`--corners-8/16`）以及 `.F18s` / `.F13r` / `.F13s` / `.F14s` 字体类；未混用上半部旧版 `--awe--*`（4pt/旧红）。
3. **避开 `app.wxss` 全局坑**：
   - 未对 `view` 假定 `box-sizing: border-box`（已在组件关键节点显式声明）。
   - 用 `<view>` + `hover-class` 替代 `<button>`，避免小程序原生按钮样式干扰。
   - 右箭头与关闭叉号默认用纯 WXSS 绘制（零切图依赖即可直接跑通）；如后续替换成项目 PNG 切图，`index.wxss` 底部已预留 `.icon-caret` / `.icon-close` 固定宽高类，防止被 `app.wxss` 全局 `image { width: 100%; height: 100%; }` 撑爆。
4. **交互细节补齐**：遮罩层已加 `catchtouchmove="noop"` 防止底层首页穿透滚动；城市网格外包 `<scroll-view>` 兜底小屏机型。
