#!/usr/bin/env python
# -*- coding: utf-8 -*-
# coding: utf-8


import warnings
warnings.filterwarnings('ignore')

# Import arcpy module
import arcpy
import os
from datetime import date


import time

# Script arguments
GDB_input = arcpy.GetParameterAsText(0)
feature_class_path = arcpy.GetParameterAsText(1)

arcpy.env.workspace=GDB_input

# Lista los campos del feature class
fields = [field.name for field in arcpy.ListFields(feature_class_path)]
GDB_input = GDB_input


def creartabladestino(feature_insumo, GDB_input):  # Crea tabla donde seran completados las columnas en funcion del campo simbolo
	x=arcpy.FeatureClassToFeatureClass_conversion(feature_insumo,out_path=os.path.join(GDB_input, 'AHT'),out_name="AREA_HOMOGENEA_TIERRA_filled")
	arcpy.DeleteFeatures_management(x)
	return "Feature de salida creado correctamente."

# Showing templates
sep= '######################################'
arrow= '--'
hasht= '##'

dominios = arcpy.da.ListDomains(GDB_input)
fields_domains = [field.name for field in dominios]


#Dominios a cambiar
#CLASE VP
name_dominio_clase_vp = 'CLASE DE TIERRAS VALOR POTENCIAL'
pos_dominio_clase_vp = next((d for d in dominios if d.name == name_dominio_clase_vp), None)
codes_clase_vp = pos_dominio_clase_vp.codedValues.items()
diccionario_clase = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_clase_vp}


#PENDIENTE
name_dominio_subclapendiente = 'SUBCLASE POR PENDIENTE'
pos_dominio_subclapendiente = next((d for d in dominios if d.name == name_dominio_subclapendiente), None)
codes_subclapendiente = pos_dominio_subclapendiente.codedValues.items()
diccionario_subclapendiente = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subclapendiente}

#CLIMA
name_dominio_subclaseclima = 'SUBCLASE POR CLIMA'
pos_dominio_subclaseclima = next((d for d in dominios if d.name == name_dominio_subclaseclima), None)
codes_subclaseclima = pos_dominio_subclaseclima.codedValues.items()
diccionario_subclaseclima = {
    'Sin Dato'
        if clase_valor.split('-')[0].replace(' ', '').lower() == 'sindato' 
        else clase_valor.split('-')[0].replace(' ', ''):
        str(clase_clave)
    for (clase_clave,clase_valor) in codes_subclaseclima
}
diccionario_subclaseclima['SN'] = '253'

#FORMA DE PENDIENTE
name_dominio_subclase_forma_pend = 'SUBCLASE POR PENDIENTE'#'FORMAS DE LA PENDIENTE'
pos_dominio_subclase_forma_pend = next((d for d in dominios if d.name == name_dominio_subclase_forma_pend), None)
codes_subclase_forma_pend = pos_dominio_subclase_forma_pend.codedValues.items()
diccionario_subclase_forma_pend = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subclase_forma_pend}

#EROSIÓN HÍDRICA
name_dominio_suberosionh = 'SUBCLASE POR EROSION HIDRICA'
pos_dominio_suberosionh = next((d for d in dominios if d.name == name_dominio_suberosionh), None)
codes_suberosionh = pos_dominio_suberosionh.codedValues.items()
diccionario_suberosionh = {
    'No hay'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nohay' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_suberosionh
}

#EROSIÓN EÓLICA
name_dominio_suberosione = 'SUBCLASE POR EROSION EOLICA'
pos_dominio_suberosione = next((d for d in dominios if d.name == name_dominio_suberosione), None)
codes_suberosione = pos_dominio_suberosione.codedValues.items()
diccionario_suberosione = {
    'No hay'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nohay' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_suberosione
}


#REMOCIÓN EN MASA
name_dominio_subremocion = 'SUBCLASE EROSION POR REMOCION EN MASA'
pos_dominio_subremocion = next((d for d in dominios if d.name == name_dominio_subremocion), None)
codes_subremocion = pos_dominio_subremocion.codedValues.items()
# diccionario_subremocion = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subremocion}
diccionario_subremocion = {
    'No hay'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nohay' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subremocion
}

#INUNDACIÓN
name_dominio_subinundacion = 'SUBCLASE POR INUNDACION'
pos_dominio_subinundacion = next((d for d in dominios if d.name == name_dominio_subinundacion), None)
codes_subinundacion = pos_dominio_subinundacion.codedValues.items()
# diccionario_subinundacion = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subinundacion}
diccionario_subinundacion = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subinundacion
}

#ENCHARCAMIENTO
name_dominio_subencharca = 'SUBCLASE POR ENCHARCAMIENTO'
pos_dominio_subencharca = next((d for d in dominios if d.name == name_dominio_subencharca), None)
codes_subencharca = pos_dominio_subencharca.codedValues.items()
# diccionario_subencharca = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subencharca}
diccionario_subencharca = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subencharca
}

#NIVEL FREÁTICO
name_dominio_subfrea = 'SUBCLASE POR FLUC DEL NIVEL FREATICO'
pos_dominio_subfrea = next((d for d in dominios if d.name == name_dominio_subfrea), None)
codes_subfrea = pos_dominio_subfrea.codedValues.items()
# diccionario_subfrea = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subfrea}
diccionario_subfrea = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subfrea
}

#PROF. EFECTIVA
name_dominio_subprof = 'SUBCLASE POR PROFUNDIDAD EFECTIVA'
pos_dominio_subprof = next((d for d in dominios if d.name == name_dominio_subprof), None)
codes_subprof = pos_dominio_subprof.codedValues.items()
# diccionario_subprof = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subprof}
diccionario_subprof = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subprof
}

#HORZ. DÉNSICOS
name_dominio_subhoriz = 'SUBCLASE POR HORIZONTES DENSICOS'
pos_dominio_subhoriz = next((d for d in dominios if d.name == name_dominio_subhoriz), None)
codes_subhoriz = pos_dominio_subhoriz.codedValues.items()
# diccionario_subhoriz = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subhoriz}
diccionario_subhoriz = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subhoriz
}

#FRAG. GRUESOS
name_dominio_subfrag = 'SUBCLASE POR FRAG GRUESOS'
pos_dominio_subfrag = next((d for d in dominios if d.name == name_dominio_subfrag), None)
codes_subfrag = pos_dominio_subfrag.codedValues.items()
# diccionario_subfrag = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subfrag}
diccionario_subfrag = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subfrag
}

#PEDREGOSIDAD
name_dominio_subpedregosidad = 'SUBCLASE POR PEDREGOSIDAD SUPERFICIAL'
pos_dominio_subpedregosidad = next((d for d in dominios if d.name == name_dominio_subpedregosidad), None)
codes_subpedregosidad = pos_dominio_subpedregosidad.codedValues.items()
# diccionario_subpedregosidad = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subpedregosidad}
diccionario_subpedregosidad = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subpedregosidad
}

#ROCOSIDAD
name_dominio_subrocos = 'SUBCLASE POR ROCOSIDAD'
pos_dominio_subrocos = next((d for d in dominios if d.name == name_dominio_subrocos), None)
codes_subrocos = pos_dominio_subrocos.codedValues.items()
# diccionario_subrocos = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subrocos}
diccionario_subrocos = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subrocos
}

#SODICIDAD
name_dominio_subsodic = 'SUBCLASE POR SODICIDAD'
pos_dominio_subsodic = next((d for d in dominios if d.name == name_dominio_subsodic), None)
codes_subsodic = pos_dominio_subsodic.codedValues.items()
# diccionario_subsodic = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subsodic}
diccionario_subsodic = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subsodic
}

#SALINIDAD
name_dominio_subsalin = 'SUBCLASE POR SALINIDAD'
pos_dominio_subsalin = next((d for d in dominios if d.name == name_dominio_subsalin), None)
codes_subsalin = pos_dominio_subsalin.codedValues.items()
# diccionario_subsalin = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subsalin}
diccionario_subsalin = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subsalin
}

#YESO
name_dominio_subyeso = 'SUBCLASE POR CONTENIDO DE YESO'
pos_dominio_subyeso = next((d for d in dominios if d.name == name_dominio_subyeso), None)
codes_subyeso = pos_dominio_subyeso.codedValues.items()
# diccionario_subyeso = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subyeso}
diccionario_subyeso = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subyeso
}

#DRENAJE ARTIFICAL
name_dominio_subdrenaje = 'SUBCLASE POR DRENAJE ARTIFICIAL'
pos_dominio_subdrenaje = next((d for d in dominios if d.name == name_dominio_subdrenaje), None)
codes_subdrenaje = pos_dominio_subdrenaje.codedValues.items()
# diccionario_subdrenaje = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subdrenaje}
diccionario_subdrenaje = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subdrenaje
}
#Quitar clave 2
# diccionario_subdrenaje.pop('Noaplicapormetodología')

#ACIDEZ INTER
name_dominio_subacidez = 'SUBCLASE POR ACIDEZ INTERCAMBIABLE'
pos_dominio_subacidez = next((d for d in dominios if d.name == name_dominio_subacidez), None)
codes_subacidez = pos_dominio_subacidez.codedValues.items()
# diccionario_subacidez = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_subacidez}
diccionario_subacidez = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_subacidez
}
#Quitar clave 2
# diccionario_subacidez.pop('Noaplicapormetodología')

#MISCELÁNEOS
name_dominio_submiscelaneos =  'SUBCLASE POR MISCELANEOS Y OTROS'
pos_dominio_submiscelaneos = next((d for d in dominios if d.name == name_dominio_submiscelaneos), None)
codes_submiscelaneos = pos_dominio_submiscelaneos.codedValues.items()
# diccionario_submiscelaneos = {str(clase_valor):str(clase_clave) for (clase_clave,clase_valor) in codes_submiscelaneos}
diccionario_submiscelaneos = {
    'No se presenta'
    if clase_valor.split('-')[0].replace(' ', '').lower() == 'nosepresenta' 
    else clase_valor.split('-')[0].replace(' ', ''):
    str(clase_clave)
    for (clase_clave,clase_valor) in codes_submiscelaneos
}

#Misceláneos que no deben llevar pendiente
miscelaneos_quitar_slope = ['MR', 'ME', 'ZM', 'FM']

#VALOR POTENCIAL
subpotencial_valor= ["-",	"-92",	"-80",	"-73",	"-67",	"-61",	"-55",	"-49",	"-44",	"-38",	"-30",	"-23",	"-17",	"-6"]
subpotencial_clave=["0",	"1",	"2",	"3",	"4",	"5",	"6",	"7",	"8",	"9",	"10",	"11",	"12",	"13"]
diccionario_subpotencial={subpotencial_valor:subpotencial_clave for (subpotencial_valor,subpotencial_clave) in zip(subpotencial_valor,subpotencial_clave)}


creartabladestino(feature_class_path ,GDB_input)

a='' ##almacena la cadena de items del simbolo que va acoplando en cada iteración
clase=0

lista_fields = ['SHAPE@', 'SIMBOLO', 'CLASE','UClimatica','PENDIENTE','EHidrica','EEolica','ERemosion', 'INUNDACION','Encharcami','FNFreatico','PEfectiva','HDensicos','FGPerfil',
				'PSuperfici','LRocosidad','LSodicidad','LSalinidad','CYeso','DArtificia','AIntercamb','Miscelaneo','VPotencial','Divipola', 'UCSuelo','Observacio','Fecha','TRelieve',
				'MParental', 'CSimbolo', 'has', 'FPendiente']

pos_area_has = lista_fields.index('has')
pos_fecha = lista_fields.index('Fecha')
pos_forma_pendiente = lista_fields.index('FPendiente')
pos_simbol = lista_fields.index('SIMBOLO')
today = date.today()


arcpy.AddMessage("\n{0} ...INICIANDO PROCESO DE DILIGENCIAMIENTO BD AGROLOGIA... {1}.".format(sep, sep))

with arcpy.da.SearchCursor(feature_class_path,lista_fields) as sCur:
	with arcpy.da.InsertCursor(os.path.join(GDB_input, 'AHT/AREA_HOMOGENEA_TIERRA_filled'),lista_fields) as iCur:
		contador_row = 0
		for row in sCur:
			print(contador_row)
			contador_row += 1
			row_list= list(row)
			simbol=row[1]
			simbolo=simbol.replace(" ", "").replace("'","") #Quitando espacios a simbolo y comillas sencillas.
			#arcpy.AddMessage("\n Buscando simbolo: {0}.".format(simbolo))

			a_clase=simbolo[0:2] 
			clase=0

			if a_clase == 'ZU': a_clase = 'TA'
			
			for indice in range(len(a_clase) , -1, -1):
				if clase !=1:
					
					a=a_clase[:indice]
					
					if str(a) in diccionario_clase:
						#arcpy.AddMessage("Encontrado en diccionario. a="+str(a))
						row_list[2]=diccionario_clase[str(a)] ## -----------------------------------------------------------Clase
						clase=1 # 1 encontrado | o no encontrado.
						posc_clase=indice
						a_climatica=simbolo[posc_clase:posc_clase+7] #Se carga el maximo de caracteres para la validación del campo UClimatica. 
					else:   #No encontrado en diccionario                 
						row_list[2]=0
						climatica=0 # 1 encontrado | o no encontrado.
						posc_clase=0
						a_climatica=simbolo[posc_clase:posc_clase+7] #Se carga el maximo de caracteres para la validación del campo UClimatica. 
			
			climatica=0
			for indice in range(len(a_climatica) , -1, -1):
				if climatica !=1:
					
					b=a_climatica[:indice]
					if str(b) in diccionario_subclaseclima:
						row_list[3]=diccionario_subclaseclima[str(b)] ## -----------------------------------------------------------UClimatica
						a=''  # se limpian las siglas coincidentes
						clase=1 # 1 encontrado | o no encontrado.
						climatica=1
						posc_climatica=posc_clase+indice
						c_pendiente=simbolo[posc_climatica:posc_climatica+3] #Se carga el maximo de caracteres para la validación del campo Pendiente. 
					else:                    
						row_list[3]=0
						climatica=0 # 1 encontrado | o no encontrado.
						posc_climatica=posc_clase
						c_pendiente=simbolo[posc_climatica:posc_climatica+3] #Se carga el maximo de caracteres para la validación del campo Pendiente. 
			   
			pendiente=0
			for indice in range(len(c_pendiente) , -1, -1):
				if pendiente !=1:
					
					c=c_pendiente[:indice]
					if str(c) in diccionario_subclapendiente:
						row_list[4]=diccionario_subclapendiente[str(c)] ## -----------------------------------------------------------Pendiente
						row_list[pos_forma_pendiente] = diccionario_subclase_forma_pend[str(c)]
						a=''  # se limpian las siglas coincidentes
						pendiente=1 # 1 encontrado | o no encontrado.
						posc_pendiente=posc_climatica+indice
						d_erosionh=simbolo[posc_pendiente:posc_pendiente+2] #Se carga el maximo de caracteres para la validación del campo ErosionH. 
					else:                    
						row_list[4]=0
						row_list[pos_forma_pendiente] = 0
						pendiente=0 # 1 encontrado | o no encontrado.
						posc_pendiente=posc_climatica
						d_erosionh=simbolo[posc_pendiente:posc_pendiente+2] #Se carga el maximo de caracteres para la validación del campo ErosionH. 
			
			erosionh=0
			
			for indice in range(len(d_erosionh) , -1, -1):
				if erosionh !=1:
					
					d=d_erosionh[:indice]
					if str(d) in diccionario_suberosionh:
						row_list[5]=diccionario_suberosionh[str(d)] ## -----------------------------------------------------------ErosionHidrica
						a=''  # se limpian las siglas coincidentes
						erosionh=1 # 1 encontrado | o no encontrado.
						posc_erosionh=posc_pendiente+indice
						e_erosione=simbolo[posc_erosionh:posc_erosionh+2] #Se carga el maximo de caracteres para la validación del campo ErosionE. 
					else:                    
						row_list[5]=0
						erosionh=0 # 1 encontrado | o no encontrado.
						posc_erosionh=posc_pendiente
						e_erosione=simbolo[posc_erosionh:posc_erosionh+2] #Se carga el maximo de caracteres para la validación del campo ErosionE
			
			erosione=0
			for indice in range(len(e_erosione) , -1, -1):
				if erosione !=1:
					e=e_erosione[:indice]
					if str(e) in diccionario_suberosione:
						row_list[6]=diccionario_suberosione[str(e)] ## -----------------------------------------------------------ErosionEolica
						a=''  # se limpian las siglas coincidentes
						erosione=1 # 1 encontrado | o no encontrado.
						posc_erosione=posc_erosionh+indice
						f_remocion=simbolo[posc_erosione:posc_erosione+3] #Se carga el maximo de caracteres para la validación del campo Remocion
					else:                    
						row_list[6]=0
						pendiente=0 # 1 encontrado | o no encontrado.
						posc_erosione=posc_erosionh
						f_remocion=simbolo[posc_erosione:posc_erosione+3] #Se carga el maximo de caracteres para la validación del campo Remocion

			remocion=0
			for indice in range(len(f_remocion) , -1, -1):
				if remocion !=1:
					f=f_remocion[:indice]
					if str(f) in diccionario_subremocion:
						row_list[7]=diccionario_subremocion[str(f)] ## -----------------------------------------------------------Remocion
						remocion=1 # 1 encontrado | o no encontrado.
						posc_remocion=posc_erosione+indice
						g_inundacion=simbolo[posc_remocion:posc_remocion+1] #Se carga el maximo de caracteres para la validación del campo inundacion
					else:                    
						row_list[7]=0
						remocion=0 # 1 encontrado | o no encontrado.
						posc_remocion=posc_erosione
						g_inundacion=simbolo[posc_remocion:posc_remocion+1] #Se carga el maximo de caracteres para la validación del campo inundacion
		
			inundacion=0
			for indice in range(len(g_inundacion) , -1, -1):
				if inundacion !=1:
					g=g_inundacion[:indice]
					if str(g) in diccionario_subinundacion:
						row_list[8]=diccionario_subinundacion[str(g)] ## -----------------------------------------------------------Inundacion
						inundacion=1 # 1 encontrado | o no encontrado.
						posc_inundacion=posc_remocion+indice
						h_encharcamiento=simbolo[posc_inundacion:posc_inundacion+1] #Se carga el maximo de caracteres para la validación del campo Encharcamiento
					else:                    
						row_list[8]=0
						inundacion=0 # 1 encontrado | o no encontrado.
						posc_inundacion=posc_remocion
						h_encharcamiento=simbolo[posc_inundacion:posc_inundacion+1] #Se carga el maximo de caracteres para la validación del campo Encharcamiento
			
			encharcamiento=0
			for indice in range(len(h_encharcamiento) , -1, -1):
				if encharcamiento !=1:
					h=h_encharcamiento[:indice]
					if str(h) in diccionario_subencharca:
						row_list[9]=diccionario_subencharca[str(h)] ## -----------------------------------------------------------Encharcamiento
						encharcamiento=1 # 1 encontrado | o no encontrado.
						posc_encharcamiento=posc_inundacion+indice
						r_drenaje=simbolo[posc_encharcamiento:posc_encharcamiento+1] #Se carga el maximo de caracteres para la validación del campo Drenaje
						# i_freatico=simbolo[posc_encharcamiento:posc_encharcamiento+1] #Se carga el maximo de caracteres para la validación del campo Freatico
					else:                    
						row_list[9]=0
						inundacion=0 # 1 encontrado | o no encontrado.
						posc_encharcamiento=posc_inundacion
						r_drenaje=simbolo[posc_encharcamiento:posc_encharcamiento+1] #Se carga el maximo de caracteres para la validación del campo Drenaje
						# i_freatico=simbolo[posc_encharcamiento:posc_encharcamiento+1] #Se carga el maximo de caracteres para la validación del campo Freatico
			
			drenaje=0
			for indice in range(len(r_drenaje) , -1, -1):
				if drenaje !=1:
					r=r_drenaje[:indice]
					if str(r) in diccionario_subdrenaje:
						row_list[19]=diccionario_subdrenaje[str(r)] ## -----------------------------------------------------------Drenaje
						drenaje=1 # 1 encontrado | o no encontrado.
						posc_drenaje=posc_encharcamiento+indice
						# s_acidez=simbolo[posc_drenaje:posc_drenaje+1] #Se carga el maximo de caracteres para la validación del campo Acidez
						i_freatico=simbolo[posc_drenaje:posc_drenaje+1] #Se carga el maximo de caracteres para la validación
					else:                    
						row_list[19]=0
						drenaje=0 # 1 encontrado | o no encontrado.
						posc_drenaje=posc_encharcamiento
						# s_acidez=simbolo[posc_drenaje:posc_drenaje+1] #Se carga el maximo de caracteres para la validación del campo Acidez
						i_freatico=simbolo[posc_drenaje:posc_drenaje+1] #Se carga el maximo de caracteres para la validación
			
			freatico=0
			for indice in range(len(i_freatico) , -1, -1):
				if freatico !=1:
					
					i=i_freatico[:indice]
					if str(i) in diccionario_subfrea:
						row_list[10]=diccionario_subfrea[str(i)] ## -----------------------------------------------------------Freatico
						freatico=1 # 1 encontrado | o no encontrado.
						posc_freatico=posc_drenaje+indice
						j_profundidad=simbolo[posc_freatico:posc_freatico+1] #Se carga el maximo de caracteres para la validación del campo profundidad
					else:                    
						row_list[10]=0
						freatico=0 # 1 encontrado | o no encontrado.
						posc_freatico=posc_drenaje
						j_profundidad=simbolo[posc_freatico:posc_freatico+1] #Se carga el maximo de caracteres para la validación del campo Profundidad
			
			profundidad=0
			for indice in range(len(j_profundidad) , -1, -1):
				if profundidad !=1:
					j=j_profundidad[:indice]
					if str(j) in diccionario_subprof:
						row_list[11]=diccionario_subprof[str(j)] ## -----------------------------------------------------------Profundidad
						profundidad=1 # 1 encontrado | o no encontrado.
						posc_profundidad=posc_freatico+indice
						k_horizonte=simbolo[posc_profundidad:posc_profundidad+1] #Se carga el maximo de caracteres para la validación del campo horizonte
					else:                    
						row_list[11]=0
						profundidad=0 # 1 encontrado | o no encontrado.
						posc_profundidad=posc_freatico
						k_horizonte=simbolo[posc_profundidad:posc_profundidad+1] #Se carga el maximo de caracteres para la validación del campo horizonte
			
			horizonte=0
			for indice in range(len(k_horizonte) , -1, -1):
				if horizonte !=1:
					k=k_horizonte[:indice]
					if str(k) in diccionario_subhoriz:
						row_list[12]=diccionario_subhoriz[str(k)] ## -----------------------------------------------------------Horizonte
						horizonte=1 # 1 encontrado | o no encontrado.
						posc_horizonte=posc_profundidad+indice
						l_frag=simbolo[posc_horizonte:posc_horizonte+1] #Se carga el maximo de caracteres para la validación del campo fragmento
					else:                    
						row_list[12]=0
						profundidad=0 # 1 encontrado | o no encontrado.
						posc_horizonte=posc_profundidad
						l_frag=simbolo[posc_horizonte:posc_horizonte+1] #Se carga el maximo de caracteres para la validación del campo fragmento
			
			frag=0
			for indice in range(len(l_frag) , -1, -1):
				if frag !=1:
					l=l_frag[:indice]
					if str(l) in diccionario_subfrag:
						row_list[13]=diccionario_subfrag[str(l)] ## -----------------------------------------------------------fragmento
						frag=1 # 1 encontrado | o no encontrado.
						posc_frag=posc_horizonte+indice
						m_pedrego=simbolo[posc_frag:posc_frag+1] #Se carga el maximo de caracteres para la validación del campo pedregosidad
					else:                    
						row_list[13]=0
						profundidad=0 # 1 encontrado | o no encontrado.
						posc_frag=posc_horizonte
						m_pedrego=simbolo[posc_frag:posc_frag+1] #Se carga el maximo de caracteres para la validación del campo pedregosidad
			
			pedrego=0
			for indice in range(len(m_pedrego) , -1, -1):
				if pedrego !=1:
					m=m_pedrego[:indice]
					if str(m) in diccionario_subpedregosidad:
						row_list[14]=diccionario_subpedregosidad[str(m)] ## -----------------------------------------------------------pedregosidad
						pedrego=1 # 1 encontrado | o no encontrado.
						posc_pedrego=posc_frag+indice
						n_roco=simbolo[posc_pedrego:posc_pedrego+1] #Se carga el maximo de caracteres para la validación del campo rocosidad
					else:                    
						row_list[14]=0
						pedrego=0 # 1 encontrado | o no encontrado.
						posc_pedrego=posc_frag
						n_roco=simbolo[posc_pedrego:posc_pedrego+1] #Se carga el maximo de caracteres para la validación del campo rocosidad
			
			roco=0
			for indice in range(len(n_roco) , -1, -1):
				if roco !=1:
					n=n_roco[:indice]
					if str(n) in diccionario_subrocos:
						row_list[15]=diccionario_subrocos[str(n)] ## -----------------------------------------------------------rocosidad
						roco=1 # 1 encontrado | o no encontrado.
						posc_roco=posc_pedrego+indice
						o_sodicidad=simbolo[posc_roco:posc_roco+1] #Se carga el maximo de caracteres para la validación del campo sodicidad
					else:                    
						row_list[15]=0
						roco=0 # 1 encontrado | o no encontrado.
						posc_roco=posc_pedrego
						o_sodicidad=simbolo[posc_roco:posc_roco+1] #Se carga el maximo de caracteres para la validación del campo sodicidad
			
			sodicidad=0
			for indice in range(len(o_sodicidad) , -1, -1):
				if sodicidad !=1:
					o=o_sodicidad[:indice]
					if str(o) in diccionario_subsodic:
						row_list[16]=diccionario_subsodic[str(o)] ## -----------------------------------------------------------sodicidad
						sodicidad=1 # 1 encontrado | o no encontrado.
						posc_sodicidad=posc_roco+indice
						p_salinidad=simbolo[posc_sodicidad:posc_sodicidad+1] #Se carga el maximo de caracteres para la validación del campo salinidad
					else:                    
						row_list[16]=0
						sodicidad=0 # 1 encontrado | o no encontrado.
						posc_sodicidad=posc_roco
						p_salinidad=simbolo[posc_sodicidad:posc_sodicidad+1] #Se carga el maximo de caracteres para la validación del campo salinidad
			
			salinidad=0
			for indice in range(len(p_salinidad) , -1, -1):
				if salinidad !=1:
					p=p_salinidad[:indice]
					if str(p) in diccionario_subsalin:
						row_list[17]=diccionario_subsalin[str(p)] ## -----------------------------------------------------------salinidad
						salinidad=1 # 1 encontrado | o no encontrado.
						posc_salinidad=posc_sodicidad+indice
						q_yeso=simbolo[posc_salinidad:posc_salinidad+1] #Se carga el maximo de caracteres para la validación del campo yeso
					else:                    
						row_list[17]=0
						salinidad=0 # 1 encontrado | o no encontrado.
						posc_salinidad=posc_sodicidad
						q_yeso=simbolo[posc_salinidad:posc_salinidad+1] #Se carga el maximo de caracteres para la validación del campo yeso
			
			yeso=0
			for indice in range(len(q_yeso) , -1, -1):
				if yeso !=1:
					q=q_yeso[:indice]
					if str(q) in diccionario_subyeso:
						row_list[18]=diccionario_subyeso[str(q)] ## -----------------------------------------------------------Yeso
						yeso=1 # 1 encontrado | o no encontrado.
						posc_yeso=posc_salinidad+indice
						# r_drenaje=simbolo[posc_yeso:posc_yeso+1] #Se carga el maximo de caracteres para la validación del campo Drenaje
						s_acidez=simbolo[posc_yeso:posc_yeso+1] #Se carga el maximo de caracteres para la validación del campo Acidez
					else:                    
						row_list[18]=0
						yeso=0 # 1 encontrado | o no encontrado.
						posc_yeso=posc_salinidad
						# r_drenaje=simbolo[posc_yeso:posc_yeso+1] #Se carga el maximo de caracteres para la validación del campo Drenaje
						s_acidez=simbolo[posc_yeso:posc_yeso+1] #Se carga el maximo de caracteres para la validación del campo Acidez
			
			acidez=0
			for indice in range(len(s_acidez) , -1, -1):
				if acidez !=1:
					s=s_acidez[:indice]
					if str(s) in diccionario_subacidez:
						row_list[20]=diccionario_subacidez[str(s)] ## -----------------------------------------------------------Acidez
						acidez=1 # 1 encontrado | o no encontrado.
						posc_acidez=posc_yeso+indice
						t_miscelaneos=simbolo[posc_acidez:posc_acidez+2] #Se carga el maximo de caracteres para la validación del campo Miscelaneos
					else:                    
						row_list[20]=0
						acidez=0 # 1 encontrado | o no encontrado.
						posc_acidez=posc_yeso
						t_miscelaneos=simbolo[posc_acidez:posc_acidez+2] #Se carga el maximo de caracteres para la validación del campo Miscelaneos
			
			miscelaneos=0
			for indice in range(len(t_miscelaneos) , -1, -1):
				if miscelaneos !=1:
					t=t_miscelaneos[:indice]
					
					if str(t) in miscelaneos_quitar_slope:
						simbolo_nuevo = simbolo.replace(c, '')
						row_list[pos_simbol] = simbolo_nuevo
						
						#Se actualiza la pendiente y forma de pendiente
						row_list[4]=0
						row_list[pos_forma_pendiente] = 0
						
						row_list[21]=diccionario_submiscelaneos[str(t)]
						miscelaneos=1 # 1 encontrado | o no encontrado.
						posc_miscelaneos=posc_acidez+indice
						u_potencial=simbolo[posc_miscelaneos:posc_miscelaneos+3]
						
					elif str(t) in diccionario_submiscelaneos:
						row_list[21]=diccionario_submiscelaneos[str(t)] ## -----------------------------------------------------------Miscelaneo
						miscelaneos=1 # 1 encontrado | o no encontrado.
						posc_miscelaneos=posc_acidez+indice
						u_potencial=simbolo[posc_miscelaneos:posc_miscelaneos+3] #Se carga el maximo de caracteres para la validación del campo Potencial
					else:                    
						row_list[21]=0
						miscelaneos=0 # 1 encontrado | o no encontrado.
						posc_miscelaneos=posc_acidez
						u_potencial=simbolo[posc_miscelaneos:posc_miscelaneos+3] #Se carga el maximo de caracteres para la validación del campo Potencial
			
			potencial=0
			for indice in range(len(u_potencial) , -1, -1):
				if potencial !=1:
					
					u=u_potencial[:indice]
					if str(u) in diccionario_subpotencial:
						row_list[22]=diccionario_subpotencial[str(u)] ## -----------------------------------------------------------Potencial
						potencial=1 # 1 encontrado | o no encontrado.
						posc_potencial=posc_miscelaneos+indice
					else:                    
						row_list[22]=0
						potencial=0 # 1 encontrado | o no encontrado.
						posc_potencial=posc_miscelaneos
			
			#Guarda fecha actual
			year_actual = today.year
			row_list[pos_fecha] = str(year_actual)
			
			#Calcula area en has
			area_has = row_list[0].getArea('PLANAR' ,"HECTARES")
			row_list[pos_area_has] = area_has
			
			
			row=tuple(row_list)
			iCur.insertRow(row)
			
			
			
arcpy.AddMessage("\n\n{0}Finalizado exitosamente!.\n".format(arrow))



