(() => {
  const root = document.currentScript.previousElementSibling
  const find = selector => root.querySelector(selector)
  const date = find('input')
  const city = find('select')
  const draw = (selector, d) => {
    const path = document.createElementNS('http://www.w3.org/2000/svg', 'path')
    path.setAttribute('d', d)
    find(selector).append(path)
  }
  for (let i = 0; i <= 48; i++) {
    const a = i * Math.PI / 48
    const pt = r => [270 + r * Math.cos(a), 277 - r * Math.sin(a)].join(' ')
    draw('.dm-rays', 'M' + pt(i % 4 ? 216 : 205) + 'L' + pt(231))
  }
  for (let i = 0; i < 12; i++) {
    draw('.dm-water', 'M0 ' + (265 + i * 5.4) + 'q90 -19 193 -3t172 -5t175 5')
  }
  function refresh() {
    const out = find('output')
    const latitude = Number(city.value)
    find('.dm-lat').textContent = latitude.toFixed(2) + '° N'
    const valid = date.value && date.validity.valid
    find('.dm-plot').style.visibility = valid ? 'visible' : 'hidden'
    if (!valid) {
      out.textContent = 'เลือกวันที่ในปี ค.ศ. 1900 ถึง 2100'
      return
    }
    const year = date.valueAsDate.getUTCFullYear()
    const day = (date.valueAsNumber - Date.UTC(year, 0, 1)) / 86400000 + 1
    const rad = Math.PI / 180
    const tilt = 23.44 * rad * Math.sin(2 * Math.PI * (day - 81) / 365.2425)
    const hours = 24 * Math.acos(-Math.tan(latitude * rad) * Math.tan(tilt)) / Math.PI
    const total = Math.round(hours * 60)
    find('.dm-sun').setAttribute('cy', 179 - (hours - 12) * 27)
    out.textContent = Math.floor(total / 60) + ' ชั่วโมง ' + total % 60 + ' นาที'
  }
  function today() {
    const parts = new Intl.DateTimeFormat('sv-SE', { timeZone: 'Asia/Bangkok' }).format(new Date())
    date.value = parts
    refresh()
  }
  find('button').addEventListener('click', today)
  city.addEventListener('change', refresh)
  date.addEventListener('input', refresh)
  today()
})()
