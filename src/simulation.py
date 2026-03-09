import numpy as np
import pandas as pd

def run_simulation(
    T: int = 104,
    demanda_base: float = 2500.0,
    stock_objetivo: float = 20000.0,
    delay_imp: float = 10.0,
    t_resol: float = 1.5,
    t_pick_opt: float = 90.0,
    lineas: float = 5.0,
    pm_base: float = 0.8,
    tpb_base: float = 140.0,
    estrategia_activa: bool = False,
    sem_inicio_estrategia: float = 16.0,
    pm_estrategia: float = 0.2,
    tpb_estrategia: float = 100.0
):
    """
    Ejecuta el modelo de Dinámica de Sistemas de ILUMINACIÓN LED.
    Retorna un DataFrame de Pandas con los resultados en el tiempo.
    """
    dt = 1
    n = T + 1

    # Condiciones iniciales
    stock = 15000.0
    pend = 50.0
    v_acum = 0.0

    # SMOOTH3 inicializado en equilibrio parcial
    oc_init = max(0, (stock_objetivo - stock) / delay_imp)  
    tau = delay_imp / 3.0
    s1 = s2 = s3 = oc_init

    # Diccionario de resultados
    R = {k: np.zeros(n) for k in ['Semana', 'Stock_Inventario', 'Pedidos_Pendientes', 'Nivel_Servicio', 
                                    'Tasa_Ventas', 'Tasa_Compras', 'Tasa_Retrasos', 'Tasa_Despacho',
                                    'Visibilidad', 'Tiempo_Picking', 'Factor_Picking', 
                                    'Ventas_Acumuladas']}

    for i in range(n):
        t = float(i)

        # Aplicación condicional de estrategia
        if estrategia_activa and t >= sem_inicio_estrategia:
            pm = pm_estrategia
            tpb = tpb_estrategia
        else:
            pm = pm_base
            tpb = tpb_base

        # Auxiliares de Visibilidad y Picking
        vis = 1 - 0.4 * pm
        tp = tpb * (1 + 0.12 * np.log(max(1, lineas)))
        fp = tp / t_pick_opt

        # Nivel de servicio y Ratio
        ped_ref = 250.0
        ratio = min(1.0, max(0, pend / ped_ref))
        ns = max(0.0, min(1.0, (1 - ratio) * vis))

        # Estacionalidad
        estac = 0.15 * np.sin(2 * np.pi * t / 52)
        tv = demanda_base * (1 + estac) * ns
        tv = min(tv, stock)

        # Reposición
        oc = max(0, (stock_objetivo - stock) / delay_imp)
        tc = s3

        # Retrasos
        fr = 1 - ns
        pick_penalty = max(0, (fp - 1) * 0.5)
        und_por_pedido = 50.0
        tr = max(0, (tv / und_por_pedido) * fr * (1 + pick_penalty))
        td = pend / t_resol

        # Guardar en registros históricos
        R['Semana'][i] = t
        R['Stock_Inventario'][i] = stock
        R['Pedidos_Pendientes'][i] = pend
        R['Nivel_Servicio'][i] = ns
        R['Tasa_Ventas'][i] = tv
        R['Tasa_Compras'][i] = tc
        R['Tasa_Retrasos'][i] = tr
        R['Tasa_Despacho'][i] = td
        R['Visibilidad'][i] = vis
        R['Tiempo_Picking'][i] = tp
        R['Factor_Picking'][i] = fp
        R['Ventas_Acumuladas'][i] = v_acum

        # Integrar para el siguiente paso (Método de Euler)
        if i < T:
            stock = max(0, stock + (tc - tv) * dt)
            pend = max(0, pend + (tr - td) * dt)
            v_acum += tv * dt
            
            s1 += (oc - s1) / tau * dt
            s2 += (s1 - s2) / tau * dt
            s3 += (s2 - s3) / tau * dt

    return pd.DataFrame(R)
