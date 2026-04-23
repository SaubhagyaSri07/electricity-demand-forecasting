import axios from "axios";

const API = "http://127.0.0.1:8000";

export const forecast24 = (data) =>
  axios.post(`${API}/forecast24`, data);

export const predictNext = (data) =>
  axios.post(`${API}/predict`, data);