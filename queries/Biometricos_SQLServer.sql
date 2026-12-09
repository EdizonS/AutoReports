SELECT DISTINCT
    b.DocumentId,
    o.CreateOn,
    d.[Description] AS City,
    c.[Description] AS Departments,
    b.Email,
    b.Mobile,
    op.Nit,
    op.Name,
    GETDATE() AS [Fecha Bloqueo],
    o.Id AS OperationId,
    e.Name AS estadoOperacion
FROM (
    SELECT
        AffiliateId,
        MAX(CreateOn) AS operationDate
    FROM Operations
    GROUP BY AffiliateId
) o1
INNER JOIN Operations o ON o.AffiliateId = o1.AffiliateId AND o.CreateOn = o1.operationDate
INNER JOIN StatusHistoryOperations sh ON o.Id = sh.OperationId
INNER JOIN PersonalData b ON b.AffiliateId = o.AffiliateId
INNER JOIN Operators op ON op.Id = o.OperatorId
INNER JOIN StateOperation e ON o.StateOperationId = e.Id
INNER JOIN TypeOperation t ON o.TypeDiscountId = t.Id
INNER JOIN Cities c ON b.CityId = c.Id
INNER JOIN Departments d ON b.DepartmentId = d.Id
CROSS APPLY (
    SELECT
        CASE
            WHEN DATEPART(WEEKDAY, GETDATE()) = 2
                THEN DATEADD(DAY, -3, CAST(CAST(GETDATE() AS DATE) AS DATETIME)) + CAST('08:00:00' AS DATETIME)
            ELSE DATEADD(DAY, -1, CAST(CAST(GETDATE() AS DATE) AS DATETIME)) + CAST('08:00:00' AS DATETIME)
        END AS FechaInicio,
        CAST(CAST(GETDATE() AS DATE) AS DATETIME) + CAST('08:00:00' AS DATETIME) AS FechaFin
) AS Rango
WHERE
    t.Code = 'OL'
    AND sh.OfficialId IS NOT NULL
     AND o.CreateOn BETWEEN Rango.FechaInicio AND Rango.FechaFin
    -- Solo para festivos se comenta la logica para calcular fechas
    -- AND o.CreateOn BETWEEN '2026-12-07 08:00:00' AND '2026-12-09 08:00:00'
ORDER BY OperationId;
