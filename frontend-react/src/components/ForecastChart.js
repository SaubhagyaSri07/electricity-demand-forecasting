import React from "react";
import {
LineChart,
Line,
XAxis,
YAxis,
CartesianGrid,
Tooltip,
ResponsiveContainer
} from "recharts";

function ForecastChart({ data }) {

return (

<ResponsiveContainer width="100%" height={350}>

<LineChart data={data}>

<CartesianGrid strokeDasharray="3 3" />

<XAxis dataKey="label" />

<YAxis />

<Tooltip />

<Line
type="monotone"
dataKey="power"
stroke="#f97316"
strokeWidth={3}
dot={{ r: 4 }}
/>

</LineChart>

</ResponsiveContainer>

);

}

export default ForecastChart;