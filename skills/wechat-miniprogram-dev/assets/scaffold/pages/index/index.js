Page({
  data: {
    title: 'Hello MiniProgram',
    items: []
  },
  onLoad(query) {
    this.setData({ items: ['条目一', '条目二'] })
  },
  onTapItem(e) {
    const index = e.currentTarget.dataset.index
    wx.showToast({ title: `点了第 ${index + 1} 条`, icon: 'none' })
  }
})
