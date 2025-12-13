import React from 'react'
import "../src/App.css"
import Activos from './components/Activos'
import Reportes from './components/Reportes'
import Usuarios from './components/Usuarios'

export default function App() {
  return (
    <>
    <Activos /> 
    <Reportes /> 
    <Usuarios />
    </>
  )
}
