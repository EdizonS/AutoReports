DECLARE @Hoy DATETIME = CAST(CAST(GETDATE() AS DATE) AS DATETIME);
DECLARE @FechaFin DATETIME = DATEADD(HOUR, 8, @Hoy);
DECLARE @FechaInicio DATETIME =
    CASE WHEN DATENAME(WEEKDAY, @Hoy) IN ('Monday','lunes')
         THEN DATEADD(DAY, -3, @FechaFin)
         ELSE DATEADD(DAY, -1, @FechaFin)
    END;

-- Solo para festivos: descomentar y ajustar
-- SET @FechaInicio = '2026-12-09 08:00:00';
-- SET @FechaFin    = '2026-12-10 08:00:00';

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
    SELECT AffiliateId, MAX(CreateOn) AS operationDate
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
WHERE t.Code = 'OL'
  AND sh.OfficialId IS NOT NULL
  AND o.CreateOn BETWEEN @FechaInicio AND @FechaFin
ORDER BY OperationId
OPTION (RECOMPILE);