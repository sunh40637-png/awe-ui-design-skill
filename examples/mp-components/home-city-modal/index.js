const DEFAULT_CITIES = [
  '墨尔本', '伦敦', '悉尼',
  '布里斯托', '布里斯班', '曼彻斯特',
  '爱丁堡', '伯明翰', '格拉斯哥',
  '利兹', '阿德莱德', '中国香港',
  '诺丁汉', '考文垂', '南安普顿',
  '珀斯', '谢菲尔德', '新加坡',
  '堪培拉', '利物浦'
];

Component({
  options: {
    styleIsolation: 'apply-shared'
  },

  properties: {
    /** 是否显示弹窗 */
    visible: {
      type: Boolean,
      value: false
    },
    /** 当前已选中的城市名称 */
    selectedCity: {
      type: String,
      value: ''
    },
    /** 城市列表（默认内置 20 个热门租房城市，支持接口动态传入） */
    cities: {
      type: Array,
      value: DEFAULT_CITIES
    },
    /** 弹窗标题 */
    title: {
      type: String,
      value: '请选择租房城市'
    },
    /** 弹窗副标题 */
    subtitle: {
      type: String,
      value: '选择租房城市后将会给您分配专属顾问'
    },
    /** 底部入口文案 */
    otherCityText: {
      type: String,
      value: '选择其他城市'
    },
    /** 点击遮罩是否允许关闭 */
    closeOnClickMask: {
      type: Boolean,
      value: true
    }
  },

  methods: {
    onSelectCity(e) {
      const { city } = e.currentTarget.dataset;
      if (!city) return;
      this.triggerEvent('select', { city });
    },

    onChooseOther() {
      this.triggerEvent('other');
    },

    onClose() {
      this.triggerEvent('close');
    },

    onMaskTap() {
      if (this.data.closeOnClickMask) {
        this.triggerEvent('close');
      }
    },

    /** 阻止弹窗底层页面穿透滚动 */
    noop() {}
  }
});
