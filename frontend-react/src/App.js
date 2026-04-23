import React, { useState } from "react";
import { forecast24, predictNext } from "./api";
import ForecastChart from "./components/ForecastChart";
import DemandHeatmap from "./components/DemandHeatmap";
import { Zap, TrendingUp, AlertTriangle, Activity } from "lucide-react";

const formatHour = (h) => {
  const hour = h % 24;
  const ampm = hour >= 12 ? "PM" : "AM";
  const formatted = hour % 12 === 0 ? 12 : hour % 12;
  return `${formatted} ${ampm}`;
};

function App() {

const [hour,setHour] = useState(18);
const [forecast,setForecast] = useState([]);
const [nextHour,setNextHour] = useState(null);
const [peak,setPeak] = useState(null);
const [avg,setAvg] = useState(null);
const [loading,setLoading] = useState(false);

const inputs = {

hour:hour,
hour_sin:Math.sin(2*Math.PI*hour/24),
hour_cos:Math.cos(2*Math.PI*hour/24),

day:27,
day_of_week:5,
month:11,
is_weekend:1,

lag_1:1.6,
lag_24:1.5,
lag_168:1.7,

rolling_mean_3:1.6,
rolling_mean_24:1.5,
rolling_mean_168:1.5
};

const runForecast = async () => {

setLoading(true)

const res = await forecast24(inputs)

const values = res.data.forecast_24_hours

const formatted = values.map((v,i)=>{

const nextHour = (hour + i + 1) % 24

return {
hour: nextHour,
label: formatHour(nextHour),
power: v
}

})

setForecast(formatted)

setPeak({
hour: res.data.peak_hour,
power: res.data.peak_power
})

setAvg(res.data.average_power)

setLoading(false)

}

const runNextHour = async () => {

const res = await predictNext(inputs)

setNextHour(res.data.predicted_power)

}

const isHighDemand = peak && avg && peak.power > avg * 1.15

return (

<div className="min-h-screen bg-gradient-to-br from-indigo-50 to-blue-100 p-10">

<div className="max-w-6xl mx-auto">

<h1 className="text-3xl font-bold text-center mb-10">
⚡ Electricity Demand Forecast
</h1>


{/* ALERT BANNER */}

{isHighDemand && (

<div className="bg-red-100 border border-red-300 text-red-800 p-4 rounded-lg flex items-center gap-3 mb-6">

<AlertTriangle />

<span>
High electricity demand expected around {formatHour(peak.hour)}.
</span>

</div>

)}


{/* CONTROL PANEL */}

<div className="bg-white rounded-xl shadow-lg p-6 mb-8">

<h2 className="text-lg font-semibold mb-4">Select Hour</h2>

<input
type="range"
min="0"
max="23"
value={hour}
onChange={(e)=>setHour(Number(e.target.value))}
className="w-full"
/>

<p className="mt-3 text-gray-700">
Current Time: <span className="font-semibold">{formatHour(hour)}</span>
</p>

<button
onClick={runNextHour}
className="mt-4 bg-orange-500 hover:bg-orange-600 text-white px-4 py-2 rounded"
>
Predict Next Hour
</button>

{nextHour && (

<p className="mt-4 text-lg">
⚡ Next Hour Demand
<span className="font-bold ml-2">
{nextHour.toFixed(2)} kW
</span>
</p>

)}

</div>


{/* FORECAST BUTTON */}

<div className="text-center mb-8">

<button
onClick={runForecast}
className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-lg shadow"
>

{loading ? "Forecasting..." : "Forecast Next 24 Hours"}

</button>

</div>


{/* ANALYTICS CARDS */}

{forecast.length>0 && (

<div className="grid grid-cols-3 gap-6 mb-8">

<div className="bg-white rounded-xl shadow p-6 flex items-center gap-4">

<Zap className="text-yellow-500"/>

<div>

<p className="text-gray-500 text-sm">Peak Hour</p>

<p className="text-xl font-bold">
{formatHour(peak.hour)}
</p>

</div>

</div>


<div className="bg-white rounded-xl shadow p-6 flex items-center gap-4">

<TrendingUp className="text-green-500"/>

<div>

<p className="text-gray-500 text-sm">Peak Demand</p>

<p className="text-xl font-bold">
{peak.power.toFixed(2)} kW
</p>

</div>

</div>


<div className="bg-white rounded-xl shadow p-6 flex items-center gap-4">

<Activity className="text-blue-500"/>

<div>

<p className="text-gray-500 text-sm">Average Demand</p>

<p className="text-xl font-bold">
{avg.toFixed(2)} kW
</p>

</div>

</div>

</div>

)}


{/* CHART */}

{forecast.length>0 && (

<div className="bg-white rounded-xl shadow-lg p-6">

<h2 className="text-lg font-semibold mb-4">
24 Hour Electricity Demand Forecast
</h2>

<ForecastChart data={forecast}/>

</div>

)}


{/* HEATMAP */}

{forecast.length > 0 && (

<div className="bg-white rounded-xl shadow-lg p-6 mt-8">

<DemandHeatmap forecast={forecast} />

</div>

)}

</div>

</div>

)

}

export default App;