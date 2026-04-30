// E-Commerce Analytics Dashboard — dashboard.js
const PAL = ['#1a73e8','#34a853','#fbbc04','#ea4335','#9c27b0','#00bcd4','#ff5722','#607d8b','#e91e63','#4caf50','#ff9800','#3f51b5'];
const BLUE='#1a73e8',GREEN='#34a853',RED='#ea4335',MUTED='#8b949e';
const BG2='#161b22',BORDER='rgba(255,255,255,0.08)';

Chart.defaults.color='#8b949e';
Chart.defaults.font.family="'Inter',sans-serif";
Chart.defaults.font.size=12;
Chart.defaults.plugins.legend.labels.usePointStyle=true;
Chart.defaults.plugins.legend.labels.padding=14;
Chart.defaults.plugins.tooltip.backgroundColor='rgba(13,17,23,0.97)';
Chart.defaults.plugins.tooltip.borderColor='rgba(26,115,232,0.5)';
Chart.defaults.plugins.tooltip.borderWidth=1;
Chart.defaults.plugins.tooltip.padding=12;

const grid=(c='rgba(255,255,255,0.05)')=>({color:c,lineWidth:1});
const fmtK=v=>v>=1e6?`$${(v/1e6).toFixed(2)}M`:v>=1000?`$${(v/1000).toFixed(1)}K`:`$${v.toFixed(0)}`;

function animateCounter(el,target,isCurrency=false,isMoney=false,suffix=''){
  const dur=1800,start=performance.now();
  const step=ts=>{
    const p=Math.min((ts-start)/dur,1),e=1-Math.pow(1-p,4),v=e*target;
    if(isCurrency) el.textContent=fmtK(v);
    else if(isMoney) el.textContent='$'+v.toFixed(2);
    else el.textContent=Math.round(v).toLocaleString()+suffix;
    if(p<1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}

fetch('data.json').then(r=>r.json()).then(d=>{
  const s=d.summary;
  animateCounter(document.getElementById('kpi-sales'), s.total_sales, true);
  animateCounter(document.getElementById('kpi-orders'), s.total_orders);
  animateCounter(document.getElementById('kpi-profit'), s.total_profit, true);
  animateCounter(document.getElementById('kpi-customers'), s.total_customers);
  animateCounter(document.getElementById('kpi-aov'), s.avg_order_value, false, true);
  animateCounter(document.getElementById('kpi-margin'), s.profit_margin, false, false, '%');

  // 1. Sales by Category (grouped bar)
  new Chart(document.getElementById('catSalesChart'),{type:'bar',data:{
    labels:d.category_sales.labels,
    datasets:[
      {label:'Sales',data:d.category_sales.sales,backgroundColor:PAL[0],borderRadius:6,borderSkipped:false},
      {label:'Profit',data:d.category_sales.profit,backgroundColor:PAL[1],borderRadius:6,borderSkipped:false}
    ]
  },options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{labels:{color:'#f0f6ff'}}},
    scales:{x:{grid:{display:false},ticks:{color:'#f0f6ff',font:{weight:'600'}}},
            y:{grid:grid(),ticks:{callback:v=>fmtK(v)}}},animation:{duration:1000}}});

  // 2. Region Pie
  new Chart(document.getElementById('regionPieChart'),{type:'doughnut',data:{
    labels:d.region_sales.labels,
    datasets:[{data:d.region_sales.values,backgroundColor:PAL.slice(0,4),borderColor:'#0d1117',borderWidth:3,hoverOffset:10}]
  },options:{responsive:true,maintainAspectRatio:false,cutout:'65%',
    plugins:{legend:{position:'bottom',labels:{color:'#f0f6ff'}},
    tooltip:{callbacks:{label:c=>` ${c.label}: ${fmtK(c.parsed)}`}}},animation:{duration:1200}}});

  // 3. YoY
  new Chart(document.getElementById('yoyChart'),{type:'bar',data:{
    labels:d.yoy_sales.labels,
    datasets:[{label:'Annual Sales',data:d.yoy_sales.values,backgroundColor:PAL.slice(0,4),borderRadius:8,borderSkipped:false}]
  },options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}},
    scales:{x:{grid:{display:false},ticks:{color:'#f0f6ff',font:{weight:'700'}}},
            y:{grid:grid(),ticks:{callback:v=>fmtK(v)}}},animation:{duration:1000}}});

  // 4. Monthly Trend
  new Chart(document.getElementById('monthlyChart'),{type:'line',data:{
    labels:d.monthly_trend.labels,
    datasets:[{label:'Monthly Sales',data:d.monthly_trend.values,borderColor:BLUE,backgroundColor:'rgba(26,115,232,0.1)',
      borderWidth:2.5,fill:true,tension:0.4,pointRadius:3,pointBackgroundColor:BLUE,pointBorderColor:'#0d1117',pointBorderWidth:2}]
  },options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}},
    scales:{x:{grid:grid(),ticks:{color:MUTED,maxRotation:45}},y:{grid:grid(),ticks:{callback:v=>fmtK(v)}}},animation:{duration:1200}}});

  // 5. Quarterly seasonal
  const qColors=[BLUE,'#34a853','#fbbc04','#ea4335'];
  const qDatasets=Object.entries(d.quarterly_trends.series).map(([yr,vals],i)=>({
    label:yr,data:vals,borderColor:qColors[i],backgroundColor:'transparent',
    borderWidth:2.5,tension:0.3,pointRadius:5,pointBackgroundColor:qColors[i],pointBorderColor:'#0d1117',pointBorderWidth:2
  }));
  new Chart(document.getElementById('quarterlyChart'),{type:'line',data:{labels:d.quarterly_trends.quarters,datasets:qDatasets},
    options:{responsive:true,maintainAspectRatio:false,
      plugins:{legend:{labels:{color:'#f0f6ff'}}},
      scales:{x:{grid:grid(),ticks:{color:'#f0f6ff',font:{weight:'700'}}},y:{grid:grid(),ticks:{callback:v=>fmtK(v)}}},animation:{duration:1000}}});

  // 6. Sub-Category Horizontal Bar
  new Chart(document.getElementById('subCatChart'),{type:'bar',data:{
    labels:d.sub_category_sales.labels.map(l=>l.length>18?l.slice(0,18)+'…':l),
    datasets:[{label:'Sales',data:d.sub_category_sales.values,backgroundColor:PAL,borderRadius:5,borderSkipped:false}]
  },options:{indexAxis:'y',responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}},
    scales:{x:{grid:grid(),ticks:{callback:v=>fmtK(v)}},y:{grid:{display:false},ticks:{color:'#f0f6ff',font:{size:10}}}},animation:{duration:900}}});

  // 7. RFM Pie
  const rfmColors=[BLUE,GREEN,'#fbbc04',RED,'#9c27b0'];
  new Chart(document.getElementById('rfmPieChart'),{type:'doughnut',data:{
    labels:d.rfm_segments.labels,
    datasets:[{data:d.rfm_segments.counts,backgroundColor:rfmColors,borderColor:'#0d1117',borderWidth:3,hoverOffset:10}]
  },options:{responsive:true,maintainAspectRatio:false,cutout:'62%',
    plugins:{legend:{position:'bottom',labels:{color:'#f0f6ff'}}},animation:{duration:1200}}});

  // 8. RFM Revenue Bar
  const rfmRevLabels=Object.keys(d.rfm_segments.revenue);
  const rfmRevVals=Object.values(d.rfm_segments.revenue);
  new Chart(document.getElementById('rfmRevenueChart'),{type:'bar',data:{
    labels:rfmRevLabels,
    datasets:[{label:'Total Revenue',data:rfmRevVals,backgroundColor:rfmColors,borderRadius:7,borderSkipped:false}]
  },options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}},
    scales:{x:{grid:{display:false},ticks:{color:'#f0f6ff',font:{size:10},maxRotation:20}},
            y:{grid:grid(),ticks:{callback:v=>fmtK(v)}}},animation:{duration:900}}});

  // 9. Top Customers
  new Chart(document.getElementById('topCustChart'),{type:'bar',data:{
    labels:d.top_customers.labels.map(l=>{const n=l.split(' ');return n[0]+' '+n[1]?.charAt(0)+'.';}),
    datasets:[{label:'Revenue',data:d.top_customers.values,backgroundColor:BLUE,borderRadius:5,borderSkipped:false}]
  },options:{indexAxis:'y',responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}},
    scales:{x:{grid:grid(),ticks:{callback:v=>fmtK(v)}},y:{grid:{display:false},ticks:{color:'#f0f6ff',font:{size:10}}}},animation:{duration:900}}});

  // 10. Discount vs Profit
  const discColors=d.discount_profit.values.map(v=>v>=0?GREEN:RED);
  new Chart(document.getElementById('discountChart'),{type:'bar',data:{
    labels:d.discount_profit.labels,
    datasets:[{label:'Avg Profit ($)',data:d.discount_profit.values,backgroundColor:discColors,borderRadius:6,borderSkipped:false}]
  },options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}},
    scales:{x:{grid:{display:false},ticks:{color:'#f0f6ff',font:{size:10}}},
            y:{grid:grid(),ticks:{callback:v=>'$'+v.toFixed(0)}}},animation:{duration:900}}});

  // 11. Profit Margin by Sub-Category
  const marginColors=d.profit_margin_sub.values.map(v=>v>=0?GREEN:RED);
  new Chart(document.getElementById('marginChart'),{type:'bar',data:{
    labels:d.profit_margin_sub.labels,
    datasets:[{label:'Profit Margin %',data:d.profit_margin_sub.values,backgroundColor:marginColors,borderRadius:5,borderSkipped:false}]
  },options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}},
    scales:{x:{grid:{display:false},ticks:{color:'#f0f6ff',font:{size:10},maxRotation:45}},
            y:{grid:grid(),ticks:{callback:v=>v+'%'}}},animation:{duration:1000}}});

  // 12. State Sales
  new Chart(document.getElementById('stateChart'),{type:'bar',data:{
    labels:d.state_sales.labels,
    datasets:[{label:'Sales',data:d.state_sales.values,backgroundColor:PAL,borderRadius:5,borderSkipped:false}]
  },options:{indexAxis:'y',responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}},
    scales:{x:{grid:grid(),ticks:{callback:v=>fmtK(v)}},y:{grid:{display:false},ticks:{color:'#f0f6ff',font:{size:10}}}},animation:{duration:900}}});

  // 13. Region Bar
  new Chart(document.getElementById('regionBarChart'),{type:'bar',data:{
    labels:d.region_profit.labels,
    datasets:[
      {label:'Sales',data:d.region_profit.sales,backgroundColor:BLUE,borderRadius:6,borderSkipped:false},
      {label:'Profit',data:d.region_profit.profit,backgroundColor:GREEN,borderRadius:6,borderSkipped:false}
    ]
  },options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{labels:{color:'#f0f6ff'}}},
    scales:{x:{grid:{display:false},ticks:{color:'#f0f6ff',font:{weight:'600'}}},
            y:{grid:grid(),ticks:{callback:v=>fmtK(v)}}},animation:{duration:1000}}});

  // Recommendations
  const recsEl=document.getElementById('recs-list');
  if(recsEl) recsEl.innerHTML=d.recommendations.map((r,i)=>`
    <div class="rec-card" style="animation:fadeInUp .5s ease ${i*.08}s both">
      <div class="rec-num">${i+1}</div>
      <div class="rec-body"><h4>${r.title}</h4><p>${r.detail}</p></div>
    </div>`).join('');
}).catch(err=>console.error('Failed to load data.json:',err));

// Scroll animations
const obs=new IntersectionObserver(entries=>entries.forEach(e=>{
  if(e.isIntersecting){e.target.style.opacity='1';e.target.style.transform='translateY(0)'}
}),{threshold:.1});
document.querySelectorAll('.card,.insight-card').forEach(el=>{
  el.style.opacity='0';el.style.transform='translateY(20px)';el.style.transition='opacity .5s ease,transform .5s ease';obs.observe(el);
});
