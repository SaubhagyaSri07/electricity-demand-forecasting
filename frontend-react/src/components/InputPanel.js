import React from "react";

export default function InputPanel({inputs,setInputs}){

  const handleChange=(e)=>{
    setInputs({...inputs,[e.target.name]:parseFloat(e.target.value)});
  };

  return(
    <div>

      <h3>Electricity Input Features</h3>

      <input name="lag_1" placeholder="lag_1"
        onChange={handleChange}/>

      <input name="lag_24" placeholder="lag_24"
        onChange={handleChange}/>

      <input name="lag_168" placeholder="lag_168"
        onChange={handleChange}/>

      <input name="rolling_mean_3"
        placeholder="rolling_mean_3"
        onChange={handleChange}/>

      <input name="rolling_mean_24"
        placeholder="rolling_mean_24"
        onChange={handleChange}/>

      <input name="rolling_mean_168"
        placeholder="rolling_mean_168"
        onChange={handleChange}/>

    </div>
  );
}