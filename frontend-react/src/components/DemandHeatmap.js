import React from "react";

function DemandHeatmap({ forecast }) {

if (!forecast || forecast.length === 0) return null;

const maxPower = Math.max(...forecast.map(f => f.power));

const getColor = (value) => {

const intensity = value / maxPower;

if (intensity > 0.85) return "bg-red-500";
if (intensity > 0.7) return "bg-orange-500";
if (intensity > 0.55) return "bg-yellow-400";
if (intensity > 0.35) return "bg-green-400";

return "bg-blue-300";
};

return (

<div>

<h2 className="text-lg font-semibold mb-4">
Electricity Demand Heatmap
</h2>

<div className="grid grid-cols-12 gap-2">

{forecast.map((item,i)=>(

<div
key={i}
className={`h-14 flex flex-col items-center justify-center text-white text-xs rounded ${getColor(item.power)}`}
>

<span>{item.label}</span>

<span>{item.power.toFixed(1)}</span>

</div>

))}

</div>

</div>

);

}

export default DemandHeatmap;