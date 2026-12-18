
import forms from "@tailwindcss/forms";

/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
    "./node_modules/@tremor/**/*.{js,ts,jsx,tsx}",
  ],

  safelist: [
    {
      pattern:
        /(bg|text|border|ring|fill|stroke)-(blue|cyan|indigo|violet|slate)-(100|200|300|400|500|600|700|800|900)/,
    },
  ],

  theme: {
    extend: {},
  },

  plugins: [forms],
};
