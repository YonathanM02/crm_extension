# CRM Extension (Odoo V18)

Este módulo es una extensión personalizada diseñada para la prueba técnica . Se Añaden capacidades de control, flujos de aprobación y metadatos de soporte técnico postventa dentro del modelo nativo de Oportunidades del CRM (`crm.lead`).

## Funcionalidades principales
- **Clasificación de Leads:** Añade segmentación por categorías (Residencial, Empresarial, Gubernamental).
- **Flujo de Aprobación en un Clic:** Botón inteligente que registra el usuario auditor y la fecha actual de forma segura.
- **Campos Computados:** Cálculo en tiempo real de los días transcurridos desde la aprobación.
- **Gestión de Instalaciones:** Manejo de condicionales visuales para instalaciones técnicas y referencias de contratos.

## Requisitos de Instalación
1. Se Clona este repositorio dentro de la carpeta de `addons` de tu entorno Odoo 18.
2. Asegurarse de tener las dependencias nativas del CRM instaladas.
3. Actualizar la lista de aplicaciones e instalar el módulo `crm_extension`.

## Pasos para realizar las pruebas
1. Ir al módulo de **CRM** y acceder al flujo de iniciativas.
2. Crear una nueva oportunidad o abrir uno de los dos registros cargados por el archivo `demo_data.xml`.
3. Validar la aparición del botón **"Aprobar Lead"** en la parte superior. Al pulsarlo, el botón desaparecerá de forma limpia y guardará los registros de auditoría inmediatamente.